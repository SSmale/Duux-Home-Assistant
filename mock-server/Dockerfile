FROM golang:1.22-alpine AS builder
WORKDIR /src
COPY go.mod main.go ./
RUN CGO_ENABLED=0 go build -o /mockduux .

FROM alpine:3.20
RUN adduser -S app
USER app
WORKDIR /app
COPY --from=builder /mockduux /usr/local/bin/mockduux
COPY fixtures /app/fixtures
EXPOSE 3000
ENTRYPOINT ["/usr/local/bin/mockduux"]
