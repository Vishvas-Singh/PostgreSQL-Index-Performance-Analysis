# Setup and Run Instructions

## Setup

1. **Create the database**
   - Open pgAdmin4 and connect to tpch server
   - Create a new database called `assignment04`
   - Open Query Tool and run the `schema.sql` file

2. **Install packages**
```bash
   pip install -r requirements.txt
```
3. **Create `.env` file for database credentials**
   
   Create a file named `.env` in the project root with these lines:
```
   DB_NAME=assignment04
   DB_USER=postgres
   DB_PASSWORD=your_password
   DB_HOST=localhost
   DB_PORT=5432
```
   Replace `your_password` with your actual PostgreSQL password.

4. **Generate data**
```bash
   python data_generation.py
```

## Running the Application
```bash
python app.py
```

Open your browser and go to `http://127.0.0.1:5000`

Press Ctrl+C to stop the server when done.

## Files

- `app.py` - Flask backend
- `data_generation.py` - generates random data
- `schema.sql` - database tables
- `templates/index.html` - web interface
- `.env.example` - copy this to `.env` and add your password