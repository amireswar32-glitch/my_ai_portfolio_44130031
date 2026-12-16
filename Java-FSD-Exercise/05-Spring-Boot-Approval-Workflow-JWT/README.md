# Approval Workflow REST API

Spring Boot + MongoDB approval workflow with JWT stored in an HttpOnly cookie and CSRF protection. Uses `users` and `requests` MongoDB collections.

## Requirements
- JDK 21
- Maven 3.9+
- MongoDB (or Docker, if configured)

## Run
1. Review `src/main/resources/application.properties`; set database connection and a strong JWT secret using environment variables/configuration.
2. Start MongoDB.
3. Run `mvn clean test` then `mvn spring-boot:run`.
4. Open Swagger UI at http://localhost:8080/swagger-ui/index.html.

Read `Approval-Workflow-Guide.html` for roles, endpoints, security, DTOs, and test sequence. Use only the sample/test accounts and rotate all development secrets before deployment.
