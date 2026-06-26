# Bank Management System

## Project Description
A console-based banking application implemented in Python that simulates core banking operations. The system provides account management, financial transactions, and transaction history tracking with persistent JSON-based data storage. Built with a modular architecture following object-oriented principles, it demonstrates fundamental banking logic, file-based persistence, and input validation — suitable as a foundational project for understanding financial application structure and data persistence patterns in Python.

## Features
- **Account Creation**: Create new bank accounts with validated personal details (name, age, PIN, initial deposit)
- **Deposit Operations**: Credit funds to existing accounts with transaction logging and balance updates
- **Withdrawal Operations**: Debit funds with balance validation and transaction recording
- **Balance Inquiry**: Real-time account balance retrieval
- **Transaction History**: Chronological records of all deposits and withdrawals per account
- **Data Persistence**: JSON-based file storage for accounts and transaction histories
- **Input Validation**: Comprehensive validation for PIN format, age limits, amount constraints, and account existence
- **Error Handling**: Structured exception handling for file operations, invalid inputs, and business logic errors
- **Modular Architecture**: Separated concerns across modules for account creation, deposits, withdrawals, and file I/O

## Project Structure
```
Bank_Management_System/
├── main.py                     # Application entry point and menu system
├── Bank_System.py              # Core banking logic and business rules
├── create_account/
│   └── create_acc.py           # Account creation and validation module
├── Deposite/
│   └── deposit.py              # Deposit processing module
├── Transaction/
│   └── withdraw.py             # Withdrawal processing module
├── utils/
│   └── file_handler.py         # JSON file I/O utilities
└── database/
    ├── person_data.json        # Customer account records
    ├── depo_his.json           # Deposit transaction history
    └── Withdraw_his.json       # Withdrawal transaction history
```

## Concepts Used
- Object-Oriented Programming (OOP) — encapsulation, classes, inheritance
- JSON file handling for persistent storage
- Exception handling with try/except blocks
- Modular programming and separation of concerns
- Data validation and sanitization
- Date/time operations with `datetime` module
- File I/O operations with context managers
- Menu-driven console interface design

## Installation
1. **Clone the repository**
   ```bash
   git clone https://github.com/harshshubham987-svg/Bank_Management_System.git
   ```
2. **Navigate to the project directory**
   ```bash
   cd Bank_Management_System
   ```

## Usage
1. Run the application:
   ```bash
   python main.py
   ```
2. Select an operation from the console menu:
   - **Create Account** → Enter name, age, 4-digit PIN, and initial deposit
   - **Deposit** → Enter account number, PIN, and amount
   - **Withdraw** → Enter account number, PIN, and amount (validates sufficient balance)
   - **Check Balance** → Enter account number and PIN
   - **Transaction History** → View deposit and withdrawal records for an account
   - **Exit** → Close the application
3. All data persists automatically in the `database/` JSON files between sessions.

## How to Run
1. Ensure Python 3.8 or higher is installed
2. Navigate to the project directory
3. Execute:
   ```bash
   python main.py
   ```

## Workflow
1. **Application Launch** — `main.py` initializes and displays the main menu
2. **User Selection** — User chooses an operation (1–6) via console input
3. **Input Collection** — System prompts for required data (account number, PIN, amount, etc.)
4. **Input Validation** — Each module validates format, range, and business rules (e.g., PIN length, minimum age, sufficient balance)
5. **Account Verification** — For transactions, system verifies account existence and PIN match against `person_data.json`
6. **Business Logic Execution** — Core logic updates account balance and creates transaction records
7. **Data Persistence** — Updated account data and transaction logs are written to respective JSON files using atomic file writes
8. **Result Display** — Success or error message returned to the user
9. **Menu Return** — Control returns to main menu for next operation

## Database Structure
| File | Description | Key Fields |
|------|-------------|------------|
| `person_data.json` | Account holder records | `account_no`, `name`, `age`, `pin`, `balance` |
| `depo_his.json` | Deposit transaction log | `account_no`, `amount`, `timestamp`, `balance_after` |
| `Withdraw_his.json` | Withdrawal transaction log | `account_no`, `amount`, `timestamp`, `balance_after` |

Data is stored as JSON arrays of objects, enabling simple file-based persistence without external database dependencies.

## Challenges Faced
- **Input Validation Complexity** — Implementing comprehensive validation for PIN format (exactly 4 digits), age constraints (18–100), positive amounts, and account number uniqueness without external libraries
- **JSON Data Integrity** — Ensuring atomic file writes to prevent corruption during concurrent read/write operations; handling malformed JSON recovery
- **Concurrency Limitations** — Managing file-based storage without database-level locking; race conditions possible under simultaneous access
- **Business Logic Consistency** — Maintaining balance consistency across three separate JSON files during transactions; rollback logic for partial failures
- **Error Handling Granularity** — Distinguishing between user input errors, file I/O errors, and business rule violations with appropriate user-facing messages

## Biggest Learnings
- **Modular Architecture in Financial Systems** — Separating account management, transaction processing, and data persistence into distinct modules improves maintainability and testability
- **File-Based Persistence Patterns** — Implementing atomic JSON writes (write to temp file, then rename) to prevent data corruption; understanding trade-offs vs. database solutions
- **Defensive Programming** — Validating at module boundaries, using custom exceptions for domain errors, and failing fast on invariant violations
- **State Management Without Database** — Tracking account balances and transaction histories across multiple JSON files while maintaining referential integrity
- **User Experience in CLI Applications** — Designing clear menu flows, informative error messages, and input recovery loops for non-technical users

## Future Improvements
- **Security Enhancements** — PIN hashing (bcrypt/argon2), encryption at rest for JSON files, session management
- **Graphical Interface** — Tkinter or PyQt GUI for improved usability
- **REST API Layer** — FastAPI/Flask backend for web/mobile integration
- **Database Migration** — SQLite or PostgreSQL for ACID compliance and concurrent access
- **Advanced Banking Features** — Interest calculation, account statements (PDF), fund transfers between accounts, loan management
- **Testing Suite** — Unit tests with pytest, integration tests for transaction flows, property-based testing for validation logic
- **Logging & Auditing** — Structured logging (JSON format), audit trails for compliance
- **Configuration Management** — Environment-based config for file paths, PIN policies, transaction limits

## Technical Requirements
- Python 3.8+
- Standard library only (`json`, `datetime`, `os`, `sys`, `pathlib`)

## Version
- **Current Version**: 1.0.0
- **Project Status**: Completed (Basic Version)

## Security Notes
> ⚠️ **Educational Purpose Only** — This project is designed for learning and portfolio demonstration. It is **not production-ready**.

- **No Encryption** — PINs and balances stored in plain text JSON files
- **No Authentication System** — No session management, token-based auth, or password hashing
- **File-Based Storage Limitations** — No ACID guarantees, vulnerable to corruption under concurrent access
- **No Input Sanitization Beyond Validation** — Direct JSON serialization without schema validation
- **No Audit Logging** — Operations not logged for security review

## Limitations
- Console-only interface (no GUI or web frontend)
- Single-user, single-process design — no multi-user concurrency support
- No password hashing or secure credential storage
- No account recovery mechanism (forgotten PIN = permanent lockout)
- Limited transaction validation (no daily limits, velocity checks, or fraud detection)
- No data backup, export, or migration utilities
- JSON files grow unbounded — no archival or compaction strategy

## Future Scope
- Migrate to SQLite for relational integrity and concurrent access
- Implement role-based access (admin, teller, customer)
- Add comprehensive test coverage (target >90%)
- CI/CD pipeline with automated testing and linting
- Docker containerization for deployment consistency
- OpenAPI/Swagger documentation for API layer

## Code Documentation Notes
- All modules include module-level docstrings
- Public functions have type hints and Google-style docstrings
- Business logic separated from I/O for testability
- Constants defined at module level for configuration (PIN length, min age, file paths)

## Contributing
Contributions are welcome for educational improvements:
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement-name`)
3. Commit changes with clear messages
4. Submit a pull request with description of changes

## License
This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## Author
**Harsh Singh**  
Python Developer | Aspiring AI Engineer | Automation Engineer  