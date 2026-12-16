# Java FSD Exercises

Three Spring Boot exercises maintained in one repository:

1. **01 - User Management** — MongoDB-backed user registration and CRUD REST API.
2. **02 - Employee Management** — employee CRUD REST API with Swagger UI (in-memory demo).
3. **03 - Approval Workflow** — MongoDB approval workflow with JWT HttpOnly-cookie authentication and CSRF protection.

## Requirements
- JDK 21 (User Management and Approval Workflow); JDK 17+ (Employee Management)
- Maven 3.9+
- MongoDB for exercises 01 and 03 (or use the included Docker Compose files where available)

Open each numbered project folder separately in VS Code. Run `mvn clean test` and then `mvn spring-boot:run` from that project's folder. Read each project README before running.

**Important:** these projects have been assembled from the project files/guides available in the user's uploaded materials. Run the build and API checks locally before submitting; this ZIP is not a claim that all three were executed in this environment.
