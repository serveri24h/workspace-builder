cp ${PROJECT_BUILD_DIR}/modules/server/django/Dockerfile ${PROJECT_PATH}/server/Dockerfile
cp ${PROJECT_BUILD_DIR}/modules/server/django/requirements.txt ${PROJECT_PATH}/server/requirements.txt

cd ${PROJECT_PATH}/server && \
    django-admin startproject api

rm ${PROJECT_PATH}/server/api/api/settings.py && \
    cp ${PROJECT_BUILD_DIR}/modules/server/django/settings.py ${PROJECT_PATH}/server/api/api/settings.py
cp ${PROJECT_BUILD_DIR}/modules/server/django/.pg_service.conf ${PROJECT_PATH}/server/api/api/.pg_service.conf