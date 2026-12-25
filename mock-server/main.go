// Mock Duux cloud API for local testing of the Home Assistant integration.
// Standard library only. See README.md.
package main

import (
	"encoding/json"
	"fmt"
	"log"
	"net/http"
	"os"
	"strconv"
	"strings"
	"sync"
)

// device is kept generic so every fixture field is passed through untouched.
type device = map[string]any

type server struct {
	mu      sync.Mutex
	devices []device
}

func newServer(path string) (*server, error) {
	b, err := os.ReadFile(path)
	if err != nil {
		return nil, err
	}
	var payload struct {
		Data []device `json:"data"`
	}
	if err := json.Unmarshal(b, &payload); err != nil {
		return nil, err
	}
	return &server{devices: payload.Data}, nil
}

func writeJSON(w http.ResponseWriter, status int, v any) {
	w.Header().Set("Content-Type", "application/json")
	w.WriteHeader(status)
	json.NewEncoder(w).Encode(v)
}

func (s *server) routes() http.Handler {
	mux := http.NewServeMux()
	// Accepts any credentials; the real API replies {"token": "..."}.
	mux.HandleFunc("POST /auth/v4/login", func(w http.ResponseWriter, r *http.Request) {
		writeJSON(w, 200, map[string]any{"token": "mock-token"})
	})
	mux.HandleFunc("GET /smarthome/sensors", func(w http.ResponseWriter, r *http.Request) {
		s.mu.Lock()
		defer s.mu.Unlock()
		writeJSON(w, 200, map[string]any{"data": s.devices, "issues": []any{}})
	})
	mux.HandleFunc("POST /sensor/{mac}/commands", s.command)
	// Test hook, not part of the Duux API: set a device's connectivity.
	mux.HandleFunc("POST /mock/{mac}/connection", s.connection)
	return mux
}

// connection sets "online", "connectionType" and "connectionUpdateDate" (all optional)
// on the device envelope, so tests can see the Connected sensor change.
func (s *server) connection(w http.ResponseWriter, r *http.Request) {
	var body map[string]any
	if json.NewDecoder(http.MaxBytesReader(w, r.Body, 4096)).Decode(&body) != nil {
		writeJSON(w, 400, map[string]any{"error": "invalid body"})
		return
	}
	mac := r.PathValue("mac")
	s.mu.Lock()
	defer s.mu.Unlock()
	for _, d := range s.devices {
		if d["deviceId"] != mac {
			continue
		}
		for _, k := range []string{"online", "connectionType", "connectionUpdateDate"} {
			if v, ok := body[k]; ok {
				d[k] = v
			}
		}
		writeJSON(w, 200, map[string]any{"success": true})
		return
	}
	writeJSON(w, 404, map[string]any{"error": fmt.Sprintf("device %s not found", mac)})
}

func (s *server) command(w http.ResponseWriter, r *http.Request) {
	var body struct {
		Command string `json:"command"`
	}
	if json.NewDecoder(http.MaxBytesReader(w, r.Body, 4096)).Decode(&body) != nil {
		writeJSON(w, 400, map[string]any{"error": "invalid body"})
		return
	}
	// Only "tune set <key> <value>" is used by the integration.
	parts := strings.Fields(body.Command)
	if len(parts) != 4 || parts[0] != "tune" || parts[1] != "set" {
		writeJSON(w, 400, map[string]any{"error": "unsupported command"})
		return
	}
	key := parts[2]
	if key == "heating" { // the integration sends "heating", the device reports "heatin"
		key = "heatin"
	}
	var val any = parts[3]
	if n, err := strconv.Atoi(parts[3]); err == nil {
		val = n
	}

	mac := r.PathValue("mac")
	s.mu.Lock()
	defer s.mu.Unlock()
	for _, d := range s.devices {
		if d["deviceId"] != mac {
			continue
		}
		latest, _ := d["latestData"].(map[string]any)
		if latest == nil {
			latest = map[string]any{}
			d["latestData"] = latest
		}
		full, _ := latest["fullData"].(map[string]any)
		if full == nil {
			full = map[string]any{}
			latest["fullData"] = full
		}
		full[key] = val
		writeJSON(w, 200, map[string]any{"success": true})
		return
	}
	writeJSON(w, 404, map[string]any{"error": fmt.Sprintf("device %s not found", mac)})
}

func main() {
	path := os.Getenv("FIXTURES")
	if path == "" {
		path = "fixtures/devices.json"
	}
	s, err := newServer(path)
	if err != nil {
		log.Fatal(err)
	}
	port := os.Getenv("PORT")
	if port == "" {
		port = "3000"
	}
	log.Printf("Mock Duux server on :%s with %d devices", port, len(s.devices))
	log.Fatal(http.ListenAndServe(":"+port, s.routes()))
}
