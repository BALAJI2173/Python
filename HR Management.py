import pandas as pd
import os

class Employee:
    def __init__(self, emp_id, name, position, salary, leaves_taken=0, performance_score=None):
        self.emp_id = emp_id
        self.name = name
        self.position = position
        self.salary = salary
        self.leaves_taken = leaves_taken
        self.performance_score = performance_score

    def update_leave(self, days):
        self.leaves_taken += days
        return f"{self.name} has taken {days} days leave. Total leaves taken: {self.leaves_taken}"

    def update_performance(self, score):
        self.performance_score = score
        return f"{self.name}'s performance score updated to {score}."

    def get_details(self):
        return {
            "ID": self.emp_id,
            "Name": self.name,
            "Position": self.position,
            "Salary": self.salary,
            "Leaves": self.leaves_taken,
            "Performance": self.performance_score
        }


class HRSystem:
    def __init__(self, filename="employees.xlsx"):
        self.filename = filename
        self.employees = {}
        self.load_from_excel()
        if not self.employees:
            self.insert_dummy_data()

    def _generate_next_id(self):
        """Automatically calculates the next Employee ID based on existing IDs."""
        if not self.employees:
            return "1000011"  # Starting ID if system is empty
        
        # Extract all IDs as integers, find the max, and add 1
        existing_ids = [int(eid) for eid in self.employees.keys()]
        return str(max(existing_ids) + 1)

    def load_from_excel(self):
        if os.path.exists(self.filename):
            try:
                df = pd.read_excel(self.filename)
                for _, row in df.iterrows():
                    emp = Employee(
                        str(row["ID"]), row["Name"], row["Position"], row["Salary"],
                        int(row["Leaves"]), row["Performance"]
                    )
                    self.employees[str(row["ID"])] = emp
            except Exception as e:
                print(f"Error loading file: {e}")

    def save_to_excel(self):
        data = [emp.get_details() for emp in self.employees.values()]
        df = pd.DataFrame(data)
        df.to_excel(self.filename, index=False)
        print("💾 Employee data saved to Excel.")

    def insert_dummy_data(self):
        dummy_data = [
            ("Alice Johnson", "HR Manager", 60000),
            ("Bob Smith", "Software Engineer", 50000),
            ("Charlie Brown", "Data Analyst", 48000)
        ]
        for name, pos, sal in dummy_data:
            new_id = self._generate_next_id()
            self.employees[new_id] = Employee(new_id, name, pos, sal)
        
        self.save_to_excel()
        print("✅ Dummy data inserted successfully.")

    def add_employee(self):
        # ID is now generated automatically
        emp_id = self._generate_next_id()
        
        print(f"Assigning Employee ID: {emp_id}")
        name = input("Enter employee name: ")
        position = input("Enter Employee position: ")
        
        try:
            salary = float(input("Enter salary: "))
            self.employees[emp_id] = Employee(emp_id, name, position, salary)
            print(f"✅ Employee {name} added successfully with ID {emp_id}.")
            self.save_to_excel()
        except ValueError:
            print("❌ Invalid salary input. Employee not added.")

    def remove_employee(self):
        emp_id = input("Enter Employee ID to remove: ")
        if emp_id in self.employees:
            del self.employees[emp_id]
            print("🗑️ Employee removed successfully.")
            self.save_to_excel()
        else:
            print("⚠️ Employee not found.")

    def record_leave(self):
        emp_id = input("Enter Employee ID: ")
        if emp_id in self.employees:
            try:
                days = int(input("Enter number of leave days: "))
                print(self.employees[emp_id].update_leave(days))
                self.save_to_excel()
            except ValueError:
                print("❌ Please enter a valid number of days.")
        else:
            print("⚠️ Employee not found.")

    def record_performance(self):
        emp_id = input("Enter Employee ID: ")
        if emp_id in self.employees:
            try:
                score = float(input("Enter performance score (1-10): "))
                print(self.employees[emp_id].update_performance(score))
                self.save_to_excel()
            except ValueError:
                print("❌ Please enter a valid number.")
        else:
            print("⚠️ Employee not found.")

    def display_employees(self):
        if not self.employees:
            print("⚠️ No employees in the system.")
            return
        
        print("\n--- Current Employee List ---")
        for emp in self.employees.values():
            details = emp.get_details()
            print(f"ID: {details['ID']} | Name: {details['Name']} | Position: {details['Position']}")

    def run(self):
        while True:
            print("\nHR Management System")
            print("1. Add Employee (Auto-ID)")
            print("2. Remove Employee")
            print("3. Record Leave")
            print("4. Record Performance")
            print("5. Display all Employees")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_employee()
            elif choice == "2":
                self.remove_employee()
            elif choice == "3":
                self.record_leave()
            elif choice == "4":
                self.record_performance()
            elif choice == "5":
                self.display_employees()
            elif choice == "6":
                print("👋 Exiting HR System.")
                break
            else:
                print("❌ Invalid choice, please try again.")


if __name__ == "__main__":
    hr_system = HRSystem()
    hr_system.run()
