# Spring Boot User Management API

MongoDB-backed user registration and CRUD REST API.

## Stack
Java 21, Spring Boot 3.5.7, Maven, Spring Data MongoDB, Swagger/OpenAPI.

## Run
1. Start MongoDB locally or with your own MongoDB instance.
2. Check `src/main/resources/application.properties` and set the MongoDB URI/database.
3. Run `mvn clean test` then `mvn spring-boot:run`.
4. Swagger UI: http://localhost:8080/swagger-ui/index.html

See `User-Management-Guide.html` for the complete walkthrough, endpoint examples and project details. Never commit real database passwords or secrets.
