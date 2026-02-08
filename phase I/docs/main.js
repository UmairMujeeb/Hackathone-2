// JavaScript bridge between Pyodide and Python code
class TodoAppBridge {
    constructor() {
        this.pyodide = null;
        this.isReady = false;
    }

    async initialize() {
        try {
            // Load Pyodide
            this.pyodide = await loadPyodide();
            
            // Load the Python todo app
            await this.pyodide.loadPackage("micropip");
            const micropip = this.pyodide.pyimport("micropip");
            
            // Add the src directory to Python path
            this.pyodide.runPython(`
                import sys
                import os
                sys.path.insert(0, './src')
            `);
            
            // Import the necessary modules
            this.pyodide.runPython(`
                from todo_app.main import task_service
                from todo_app.services.task_service import TaskService
                from todo_app.cli.interface import CLIInterface
                
                # Create a web-compatible CLI interface
                web_cli = CLIInterface(task_service)
            `);
            
            this.isReady = true;
            console.log("TodoAppBridge initialized successfully");
        } catch (error) {
            console.error("Failed to initialize TodoAppBridge:", error);
            throw error;
        }
    }

    async executeCommand(command) {
        if (!this.isReady) {
            throw new Error("Bridge not initialized. Call initialize() first.");
        }

        try {
            // Execute the command in the Python environment
            const result = this.pyodide.runPython(`
                import io
                from contextlib import redirect_stdout
                
                # Capture the output
                f = io.StringIO()
                with redirect_stdout(f):
                    # Process the command
                    if hasattr(web_cli, command):
                        method = getattr(web_cli, command)
                        method()
                    else:
                        print(f"Unknown command: {command}")
                
                f.getvalue()
            `);
            
            return result;
        } catch (error) {
            console.error("Error executing command:", error);
            return `Error: ${error.message}`;
        }
    }

    // Wrapper methods for specific functionality
    async addTask(title, description = "", priority = "medium", tags = []) {
        if (!this.isReady) {
            throw new Error("Bridge not initialized. Call initialize() first.");
        }

        try {
            const result = this.pyodide.runPython(`
                import io
                from contextlib import redirect_stdout
                
                f = io.StringIO()
                with redirect_stdout(f):
                    try:
                        task = task_service.add_task("${title}", "${description}", "${priority}", ${JSON.stringify(tags)})
                        print(f"Task added with ID {task.id}")
                    except Exception as e:
                        print(f"Error: {str(e)}")
                
                f.getvalue()
            `);
            
            return result;
        } catch (error) {
            console.error("Error adding task:", error);
            return `Error: ${error.message}`;
        }
    }

    async listTasks() {
        if (!this.isReady) {
            throw new Error("Bridge not initialized. Call initialize() first.");
        }

        try {
            const result = this.pyodide.runPython(`
                import io
                from contextlib import redirect_stdout
                
                f = io.StringIO()
                with redirect_stdout(f):
                    tasks = task_service.list_tasks()
                    if not tasks:
                        print("No tasks found.")
                    else:
                        print("\\nTasks:")
                        for task in tasks:
                            status = "✓" if task.completed else "○"
                            priority_indicator = {"high": "H", "medium": "M", "low": "L"}
                            print(f"{status} [{task.id}] {task.title} ({priority_indicator[task.priority]} priority)")
                            if task.description:
                                print(f"    Description: {task.description}")
                            if task.tags:
                                print(f"    Tags: {', '.join(task.tags)}")
                            print(f"    Created: {task.created_at.strftime('%Y-%m-%d %H:%M:%S')}")
                
                f.getvalue()
            `);
            
            return result;
        } catch (error) {
            console.error("Error listing tasks:", error);
            return `Error: ${error.message}`;
        }
    }

    async deleteTask(taskId) {
        if (!this.isReady) {
            throw new Error("Bridge not initialized. Call initialize() first.");
        }

        try {
            const result = this.pyodide.runPython(`
                import io
                from contextlib import redirect_stdout
                
                f = io.StringIO()
                with redirect_stdout(f):
                    success = task_service.delete_task(${taskId})
                    if success:
                        print(f"Task ${taskId} deleted successfully!")
                    else:
                        print(f"Task with ID ${taskId} not found!")
                
                f.getvalue()
            `);
            
            return result;
        } catch (error) {
            console.error("Error deleting task:", error);
            return `Error: ${error.message}`;
        }
    }

    async markTaskComplete(taskId) {
        if (!this.isReady) {
            throw new Error("Bridge not initialized. Call initialize() first.");
        }

        try {
            const result = this.pyodide.runPython(`
                import io
                from contextlib import redirect_stdout
                
                f = io.StringIO()
                with redirect_stdout(f):
                    task = task_service.mark_task_complete(${taskId})
                    if task:
                        print(f"Task ${taskId} marked as complete!")
                    else:
                        print(f"Task with ID ${taskId} not found!")
                
                f.getvalue()
            `);
            
            return result;
        } catch (error) {
            console.error("Error marking task complete:", error);
            return `Error: ${error.message}`;
        }
    }

    async searchTasks(query) {
        if (!this.isReady) {
            throw new Error("Bridge not initialized. Call initialize() first.");
        }

        try {
            const result = this.pyodide.runPython(`
                import io
                from contextlib import redirect_stdout
                
                f = io.StringIO()
                with redirect_stdout(f):
                    results = task_service.search_tasks("${query}")
                    
                    if not results:
                        print("No tasks found matching your criteria.")
                    else:
                        print(f"\\nSearch results for '${query}':")
                        for task in results:
                            status = "✓" if task.completed else "○"
                            priority_indicator = {"high": "H", "medium": "M", "low": "L"}
                            print(f"{status} [{task.id}] {task.title} ({priority_indicator[task.priority]} priority)")
                            if task.description:
                                print(f"    Description: {task.description}")
                            if task.tags:
                                print(f"    Tags: {', '.join(task.tags)}")
                
                f.getvalue()
            `);
            
            return result;
        } catch (error) {
            console.error("Error searching tasks:", error);
            return `Error: ${error.message}`;
        }
    }
}

// Export the bridge for use in other modules
if (typeof module !== 'undefined' && module.exports) {
    module.exports = TodoAppBridge;
}