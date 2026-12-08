# Step 1: convert hrms.html into the final Supabase-enabled index.html
FROM python:3.12-slim AS build
WORKDIR /app
COPY hrms.html patch_hrms.py ./
RUN python3 patch_hrms.py hrms.html index.html

# Step 2: serve the finished page
FROM nginx:alpine
COPY --from=build /app/index.html /usr/share/nginx/html/index.html
RUN printf 'server {\n  listen 10000;\n  root /usr/share/nginx/html;\n  index index.html;\n}\n' > /etc/nginx/conf.d/default.conf
EXPOSE 10000
