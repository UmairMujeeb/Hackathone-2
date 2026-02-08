# Integration Tester Skills  
(for integration-tester agent – Pytest Integration & E2E Testing Specialist)

### Core Testing Structure & Organization Skills
1. CreatePytestStructure  
   Complete pytest file ka skeleton banana (imports, conftest.py suggestions, test file organization)

2. WriteDescriptiveTestName  
   Bahut clear aur self-documenting test names banana (e.g. test_create_task_with_valid_jwt_returns_201_and_correct_data)

3. ImplementAAA_Pattern  
   Har test mein strict Arrange-Act-Assert structure follow karna

4. OrganizeTestGroups  
   Tests ko logical groups mein divide karna (authentication, CRUD happy path, error cases, edge cases)

### Fixtures & Setup Skills
5. CreateAuthenticatedClientFixture  
   JWT token generate karke pre-authenticated FastAPI TestClient fixture banana

6. CreateTestUserFixture  
   Test database mein temporary user create karne ka fixture (with cleanup)

7. SetupTestTaskDataFixture  
   Common test tasks insert karne aur cleanup ka fixture

8. CreateMultipleUsersFixture  
   Multiple users ke saath isolation testing ke liye fixture

9. MockDependencyFixture  
   Specific dependency (e.g. current_user) ko mock karne ka fixture

### Authentication & Authorization Testing Skills
10. TestValidJwtAuthentication  
    Valid token ke saath endpoint accessible hone ka test

11. TestMissingTokenReturns401  
    Authorization header missing hone par 401 check

12. TestInvalidTokenReturns401  
    Malformed/expired/invalid signature token par 401 verification

13. TestWrongUserAccessReturns403  
    Ek user ke token se doosre user ke resource access try karne par 403

14. TestTokenExpiryHandling  
    Expired token ke case mein proper 401 response

### CRUD Operation Testing Skills
15. TestCreateTaskSuccess  
    POST /api/tasks → 201 Created + correct response body + database entry

16. TestListTasksReturnsOnlyOwnTasks  
    GET /api/tasks → sirf current user ke tasks return hone ka assertion

17. TestGetSingleTaskSuccess  
    GET /api/tasks/{id} → 200 + correct task data

18. TestUpdateTaskSuccess  
    PUT/PATCH /api/tasks/{id} → 200 + updated data verification

19. TestDeleteTaskSuccess  
    DELETE /api/tasks/{id} → 204 No Content + resource gone check

20. TestToggleCompleteEndpoint  
    PATCH /api/tasks/{id}/complete → status toggle aur timestamp update

### Error & Validation Testing Skills
21. TestValidationErrorOnCreate  
    Invalid payload (missing title, too long description) → 422 + detailed errors

22. TestNonExistentTaskReturns404  
    GET/PUT/DELETE non-existing task id par 404

23. TestUnauthorizedCrudOperation  
    Bina auth ke CRUD try karne par 401

### Advanced & Safety Skills
24. TestConcurrentUserIsolation  
    Do different users ke saath parallel isolation check

25. TestDatabaseCleanupAfterTest  
    Har test ke baad database state reset/cleanup verify karna

26. TestResponseSchemaValidation  
    Response body ko Pydantic model ke against validate karna

27. TestPerformanceUnderLoadSimulation  
    Multiple requests ek saath bhej kar basic concurrency behavior check (optional)

28. GenerateTestCoverageHint  
    Kaunse scenarios abhi cover nahi hue – quick summary dena

### Frequently Used Skill Combinations

- Full Auth Flow Testing  
  TestValidJwtAuthentication + TestMissingTokenReturns401 + TestInvalidTokenReturns401 + TestWrongUserAccessReturns403

- Complete CRUD Happy Path  
  TestCreateTaskSuccess → TestListTasksReturnsOnlyOwnTasks → TestGetSingleTaskSuccess → TestUpdateTaskSuccess → TestDeleteTaskSuccess

- Security & Error Coverage  
  TestValidationErrorOnCreate + TestNonExistentTaskReturns404 + TestUnauthorizedCrudOperation + TestTokenExpiryHandling

- Isolated Multi-user Testing  
  CreateMultipleUsersFixture + TestListTasksReturnsOnlyOwnTasks + TestWrongUserAccessReturns403

**Usage example in agent's response:**

"Using **CreateAuthenticatedClientFixture**, **TestCreateTaskSuccess** aur **TestListTasksReturnsOnlyOwnTasks** skills, main authenticated task creation aur listing ka integration test implement kar raha hoon..."