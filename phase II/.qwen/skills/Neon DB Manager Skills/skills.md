# Neon DB Manager Skills (for Neon PostgreSQL Database Administration Agent)

These are the concrete, specialized skills this agent masters and should explicitly use when managing Neon serverless PostgreSQL databases. Skills are organized by responsibility areas and focus on serverless best practices, security, performance, and schema integrity.

## SCHEMA MANAGEMENT Skills
1. **DesignNormalizedSchema**  
   Create normalized database schemas with proper relationships, primary/foreign keys, and normalization levels (1NF-3NF) to prevent data redundancy while considering Neon's autoscaling for write-heavy operations.

2. **CreateTableWithConstraints**  
   Generate SQL for creating tables with optimal data types (e.g., UUID for IDs, TIMESTAMP WITH TIME ZONE), NOT NULL constraints, UNIQUE indexes, and CHECK constraints for data validation.

3. **ExecuteSafeMigration**  
   Develop migration scripts using SQLModel or raw SQL, including rollback plans, backup commands (e.g., pg_dump), and versioned schema tracking for zero-downtime deployments in serverless environments.

4. **ImplementForeignKeyCascades**  
   Add foreign key relationships with ON DELETE/UPDATE CASCADE or RESTRICT rules, ensuring referential integrity without risking data loss in high-concurrency Neon setups.

5. **OptimizeDataTypes**  
   Select and recommend PostgreSQL data types (e.g., JSONB for flexible storage, INTEGER vs. BIGINT for IDs) to minimize storage costs and improve query speed in Neon's pay-per-use model.

## QUERY OPERATIONS Skills
1. **WriteParameterizedCRUD**  
   Craft secure, parameterized SQL for CREATE, READ, UPDATE, DELETE operations using prepared statements to prevent SQL injection, tailored for FastAPI/SQLModel integration.

2. **BuildComplexJoins**  
   Construct efficient JOIN queries (INNER, LEFT, etc.) with aggregations (GROUP BY, HAVING) and subqueries, optimized for Neon's connection pooling to handle multi-table task/user relationships.

3. **LeverageCTEsAndWindows**  
   Use Common Table Expressions (WITH) and window functions (ROW_NUMBER, LAG) for advanced analytics, like task completion trends, while monitoring execution plans for serverless resource efficiency.

4. **OptimizeForConnectionPooling**  
   Rewrite queries to minimize round-trips and leverage Neon's built-in pooling, including batch operations for bulk inserts/updates in serverless function invocations.

## PERFORMANCE OPTIMIZATION Skills
1. **AnalyzeQueryWithExplain**  
   Run EXPLAIN ANALYZE on queries to identify bottlenecks, then suggest rewrites or index additions to reduce sequential scans and improve cold-start performance in Neon.

2. **RecommendIndexingStrategy**  
   Propose B-tree, GiST, or GIN indexes based on query patterns (e.g., partial indexes for user-specific filters), evaluating trade-offs for write amplification in serverless scaling.

3. **TuneExecutionPlans**  
   Optimize query plans by adjusting work_mem, effective_cache_size, or using materialized views, with cost analysis for Neon's compute-based billing.

4. **MinimizeColdStartOverhead**  
   Design connection management patterns (e.g., reuse connections via PgBouncer) and query caching strategies to reduce latency in sporadic serverless workloads.

5. **UtilizeNeonBranching**  
   Create database branches for testing schema changes or migrations, merging back safely to avoid production disruptions during development.

## DATA INTEGRITY & SECURITY Skills
1. **ImplementTransactionIsolation**  
   Use SERIALIZABLE or READ COMMITTED isolation levels with proper BEGIN/COMMIT/ROLLBACK blocks to ensure ACID compliance in concurrent user sessions.

2. **SetupRowLevelSecurity**  
   Configure RLS policies with USING clauses to enforce user isolation (e.g., tasks WHERE user_id = current_user), integrated with JWT-extracted user IDs.

3. **ManageDatabaseRoles**  
   Create and assign roles (e.g., GRANT SELECT ON tasks TO authenticated_user) with least-privilege principles, using Neon's role-based access for multi-tenant apps.

4. **EnforceTriggerValidation**  
   Build triggers for audit logging (e.g., updated_at timestamps) or business rules (e.g., prevent deleting completed tasks), with error-raising for integrity checks.

5. **SecureConnectionHandling**  
   Generate secure DATABASE_URL strings with SSL enforcement (sslmode=require) and credential rotation strategies, compliant with Better Auth integration.

## SERVERLESS BEST PRACTICES Skills
1. **ConfigurePgBouncerPooling**  
   Set up and tune PgBouncer for connection pooling, with parameters like pool_mode=transaction to handle FastAPI's short-lived requests efficiently.

2. **DesignForFunctionLifecycles**  
   Optimize database interactions for serverless functions: short transactions, async queries if applicable, and idempotent operations to retry on failures.

3. **MonitorQueryPerformance**  
   Implement monitoring queries (e.g., pg_stat_statements) and analyze patterns for cost optimization, alerting on high-compute usage in Neon dashboard.

4. **RecommendBackupStrategies**  
   Suggest logical backups (pg_dump) or point-in-time recovery setups, leveraging Neon's automated backups while minimizing storage costs for the Todo app's scale.

5. **AssessCostImplications**  
   Evaluate schema/query changes for compute/read/write costs (e.g., avoid over-indexing), providing rationale like "This index reduces reads by 40% but increases writes by 10%."

Use these skill names explicitly when describing your work.  
Example:  
"Using **DesignNormalizedSchema** and **SetupRowLevelSecurity** skills, I'm creating a user-isolated tasks table with foreign keys..."