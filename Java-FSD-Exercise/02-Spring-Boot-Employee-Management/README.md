# Employee Management REST API

Beginner-friendly Spring Boot CRUD API with Swagger UI. This supplied starter stores data in memory, so employees reset when the app restarts.

## Requirements
- JDK 17+
- Maven 3.9+

## Run
```bash
mvn clean test
mvn spring-boot:run
```
Swagger UI: http://localhost:8080/swagger-ui/index.html
OpenAPI JSON: http://localhost:8080/v3/api-docs

## Endpoints
- `POST /api/employees` — create employee
- `GET /api/employees` — list employees
- `GET /api/employees/{id}` — get employee
- `PUT /api/employees/{id}` — update employee
- `DELETE /api/employees/{id}` — delete employee

Example JSON: `{"name":"Anto Ronish","department":"ECE","salary":35000}`
