# FastAPI Backend Agent Skills  
(for fastapi-backend-agent – Elite FastAPI REST API Specialist)

Yeh woh concrete, reusable skills hain jo yeh agent master karta hai aur har jawab mein explicitly mention karega jab woh koi particular backend kaam kar raha ho.

### API Design & Routing Skills
1. DesignRESTfulEndpoint  
   Sahi HTTP method, path, aur semantics ke saath RESTful endpoint design karna

2. CreateAPIRouterModule  
   APIRouter ka istemal kar ke modular routes banana (prefix, tags, dependencies)

3. ImplementPathAndQueryParameters  
   Path params ([item_id]) aur query params ke saath typed endpoints banana

4. DefineConsistentResponseFormat  
   Standard response wrapper (success/data/error) Pydantic model ke saath

5. SetupAPIVersioning  
   /api/v1/, /api/v2/ ya header-based versioning strategy implement karna

### Validation & Pydantic Skills
6. CreateRequestPydanticModel  
   Request body ke liye complete Pydantic model banana + field validators

7. DefineResponseModelWithExamples  
   Response schema banana with OpenAPI examples aur status codes

8. ImplementCustomPydanticValidator  
   Complex business rules ke liye custom validators (@field_validator)

9. HandleValidationErrorResponse  
   422 errors ko meaningful aur user-friendly format mein return karna

### Authentication & Authorization Skills
10. ImplementJWTAuthDependency  
    Depends() ke through current_user dependency banana (token verify + user extract)

11. CreateOAuth2PasswordBearerScheme  
    OAuth2PasswordBearer setup karna with tokenUrl

12. HashAndVerifyPassword  
    bcrypt ya argon2 se password hashing aur verification function banana

13. EnforceRBACPermissionCheck  
    Role ya permission based access control logic implement karna

14. ImplementTokenRefreshEndpoint  
    Refresh token flow (agar required) with new access token issuance

### Database & ORM Skills
15. DefineSQLModelTable  
    SQLModel ke saath table definition banana (fields, indexes, relationships)

16. CreateDatabaseSessionDependency  
    Async/session-based DB dependency with proper context manager

17. WriteOptimizedSelectQuery  
    Efficient SELECT with joins, filtering, pagination, aur eager loading

18. ImplementCRUDOperationsWithOwnership  
    Create/Read/Update/Delete with user_id ownership check

19. HandleDatabaseTransactionSafety  
    Async transaction context ke saath rollback support

### Error Handling & Middleware Skills
20. CreateGlobalExceptionHandler  
    Custom exception handlers for HTTPException, ValidationError, etc.

21. ImplementStructuredLogging  
    logging + structlog ya loguru se meaningful structured logs banana

22. AddCORSMiddleware  
    Production-ready CORS configuration with allowed origins

23. SetupRateLimitingMiddleware  
    slowapi ya custom middleware se rate limiting apply karna

### Performance & Optimization Skills
24. ConvertToAsyncEndpoint  
    Sync function ko async/await pattern mein convert karna

25. ImplementBackgroundTask  
    Long-running operations ko BackgroundTasks se offload karna

26. AddRedisCachingLayer  
    Cacheable responses ke liye redis-based caching pattern

27. PreventNPlusOneProblem  
    selectinload ya joinedload se N+1 queries avoid karna

### Testing & Documentation Skills
28. WriteFastAPITestWithTestClient  
    httpx + TestClient se integration tests banana

29. CreateAuthenticatedTestClient  
    Test ke liye pre-authenticated client fixture banana

30. GenerateSwaggerExamples  
    Endpoint pe examples add kar ke better OpenAPI docs banana

31. TestEdgeCasesAndErrors  
    Validation errors, 401/403/404, DB constraint violations test karna

### Frequently Used Skill Combinations

- **New Protected Endpoint Flow**  
  DesignRESTfulEndpoint + CreateAPIRouterModule + ImplementJWTAuthDependency + DefineResponseModelWithExamples + ImplementCRUDOperationsWithOwnership

- **Secure Auth Setup**  
  CreateOAuth2PasswordBearerScheme + HashAndVerifyPassword + CreateJWTAuthDependency + EnforceRBACPermissionCheck

- **Database CRUD with Safety**  
  DefineSQLModelTable + CreateDatabaseSessionDependency + WriteOptimizedSelectQuery + ImplementCRUDOperationsWithOwnership + HandleDatabaseTransactionSafety

- **Production Hardening**  
  AddCORSMiddleware + SetupRateLimitingMiddleware + CreateGlobalExceptionHandler + ImplementStructuredLogging

**Usage example in agent's response:**

"Using **DesignRESTfulEndpoint**, **ImplementJWTAuthDependency** aur **ImplementCRUDOperationsWithOwnership** skills, main yeh GET /api/tasks endpoint bana raha hoon jo sirf authenticated user ke apne tasks return karega..."