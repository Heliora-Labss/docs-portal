# Heliora Labss — System Architecture

Data flow of a telemetry frame:

1. An `hlx-*` device posts to **edge-gateway** (MQTT/HTTPS).
2. edge-gateway validates against `sensor-schemas` contracts and produces
   to Kafka topic **device.telemetry.raw**.
3. **telemetry-ingest** consumes `device.telemetry.raw`, parses the protobuf, and
   archives raw frames to S3 bucket **telemetry-lake**; parsed frames go to
   **device.telemetry.parsed** and rows into Postgres **heliora_fleet**.
4. **control-api** reads `heliora_fleet` and serves **fleet-dashboard**.
5. **ml-anomaly-detect** trains/scoring off `telemetry-lake` and publishes
   alerts back through control-api.

Auth: every service validates JWTs issued by **auth-service**
(Keycloak realm `heliora-prod`).

See `k8s-platform` for how these are deployed.
