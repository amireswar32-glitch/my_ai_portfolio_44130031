# Before submitting to your trainer

- [ ] Open each numbered project as its own folder in VS Code.
- [ ] Confirm JDK and Maven: `java -version`, `mvn -version`.
- [ ] Start MongoDB before projects 01 and 03.
- [ ] In each project run `mvn clean test` and confirm `BUILD SUCCESS`.
- [ ] Run each project with `mvn spring-boot:run`; check its startup log.
- [ ] Test endpoints in Swagger UI. Stop one server before starting another if both use port 8080.
- [ ] Remove local passwords, tokens, and private data from configuration before pushing.
- [ ] Push the root folder to a **public** GitHub repository and send its URL to your trainer.

The three projects are separate Spring Boot applications and each has its own `pom.xml`.
