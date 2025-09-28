docker compose \
    -f modules/docker-compose-base.yaml \
    -f modules/ingress/ingress.yaml \
    -f modules/database/postgres.yaml \
    config \
    --no-interpolate \
    > ${PROJECT_PATH}/docker-compose.yaml
