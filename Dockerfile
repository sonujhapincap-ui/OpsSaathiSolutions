# Step 1: convert hrms.html into the final site (index.html + offline files)
FROM python:3.12-slim AS build
WORKDIR /app
COPY hrms.html patch_hrms.py ./
RUN mkdir -p site && python3 patch_hrms.py hrms.html site/index.html

# Step 2: serve the finished site
FROM nginx:alpine
COPY --from=build /app/site/ /usr/share/nginx/html/
RUN printf 'server {\n  listen 10000;\n  root /usr/share/nginx/html;\n  index index.html;\n  location = /sw.js { add_header Cache-Control "no-cache"; }\n  location = /manifest.webmanifest { add_header Cache-Control "no-cache"; }\n}\n' > /etc/nginx/conf.d/default.conf
EXPOSE 10000
