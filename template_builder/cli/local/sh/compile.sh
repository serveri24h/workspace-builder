cd ${PROJECT_BUILD_DIR}
docker compose \
    -f modules/docker-compose-base.yaml \
    -f modules/ingress/ingress.yaml \
    -f modules/database/postgres.yaml \
    -f modules/server/django/django.yaml \
    config \
    --no-interpolate \
    --no-path-resolution \
    > ${PROJECT_PATH}/docker-compose.yaml
