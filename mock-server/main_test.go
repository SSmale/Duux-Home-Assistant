package main

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
)

func newTestServer(t *testing.T) *httptest.Server {
	t.Helper()
	s, err := newServer("fixtures/devices.json")
	if err != nil {
		t.Fatal(err)
	}
	return httptest.NewServer(s.routes())
}

func post(t *testing.T, url, body string) *http.Response {
	t.Helper()
	r, err := http.Post(url, "application/json", strings.NewReader(body))
	if err != nil {
		t.Fatal(err)
	}
	return r
}

func fullData(t *testing.T, base, mac string) map[string]any {
	t.Helper()
	r, _ := http.Get(base + "/smarthome/sensors")
	var out struct {
		Data []struct {
			DeviceID   string `json:"deviceId"`
			LatestData struct {
				FullData map[string]any `json:"fullData"`
			} `json:"latestData"`
		} `json:"data"`
	}
	json.NewDecoder(r.Body).Decode(&out)
	for _, d := range out.Data {
		if d.DeviceID == mac {
			return d.LatestData.FullData
		}
	}
	t.Fatalf("device %s not listed", mac)
	return nil
}

func TestLoginReturnsToken(t *testing.T) {
	ts := newTestServer(t)
	defer ts.Close()
	r := post(t, ts.URL+"/auth/v4/login", `{"username":"a","password":"b"}`)
	var out map[string]any
	json.NewDecoder(r.Body).Decode(&out)
	if out["token"] == "" || out["token"] == nil {
		t.Fatalf("no token in %v", out)
	}
}

func TestCommandChangesState(t *testing.T) {
	ts := newTestServer(t)
	defer ts.Close()
	mac := "AA:00:00:00:00:01"
	post(t, ts.URL+"/sensor/"+mac+"/commands", `{"command":"tune set power 00"}`)
	if fullData(t, ts.URL, mac)["power"] != float64(0) {
		t.Fatal("power not changed")
	}
	post(t, ts.URL+"/sensor/"+mac+"/commands", `{"command":"tune set heating 3"}`)
	if fullData(t, ts.URL, mac)["heatin"] != float64(3) {
		t.Fatal("heating should map to heatin")
	}
}

func TestUnknownDevice404(t *testing.T) {
	ts := newTestServer(t)
	defer ts.Close()
	if r := post(t, ts.URL+"/sensor/nope/commands", `{"command":"tune set power 1"}`); r.StatusCode != 404 {
		t.Fatalf("got %d", r.StatusCode)
	}
}

func TestBadCommand400(t *testing.T) {
	ts := newTestServer(t)
	defer ts.Close()
	if r := post(t, ts.URL+"/sensor/AA:00:00:00:00:01/commands", `{"command":"reboot"}`); r.StatusCode != 400 {
		t.Fatalf("got %d", r.StatusCode)
	}
}

func TestOversizedBody400(t *testing.T) {
	ts := newTestServer(t)
	defer ts.Close()
	big := `{"command":"` + strings.Repeat("a", 8192) + `"}`
	if r := post(t, ts.URL+"/sensor/AA:00:00:00:00:01/commands", big); r.StatusCode != 400 {
		t.Fatalf("got %d", r.StatusCode)
	}
}

func TestConnectionHookChangesEnvelope(t *testing.T) {
	ts := newTestServer(t)
	defer ts.Close()
	mac := "AA:00:00:00:00:01"
	r := post(t, ts.URL+"/mock/"+mac+"/connection", `{"online": false, "connectionType": "tcp"}`)
	if r.StatusCode != 200 {
		t.Fatalf("status %d", r.StatusCode)
	}
	g, _ := http.Get(ts.URL + "/smarthome/sensors")
	var out struct {
		Data []map[string]any `json:"data"`
	}
	json.NewDecoder(g.Body).Decode(&out)
	for _, d := range out.Data {
		if d["deviceId"] == mac {
			if d["online"] != false || d["connectionType"] != "tcp" {
				t.Fatalf("not applied: %v", d)
			}
			return
		}
	}
	t.Fatal("device missing")
}

func TestConnectionHookUnknownDevice404(t *testing.T) {
	ts := newTestServer(t)
	defer ts.Close()
	if r := post(t, ts.URL+"/mock/nope/connection", `{"online": false}`); r.StatusCode != 404 {
		t.Fatalf("status %d", r.StatusCode)
	}
}
