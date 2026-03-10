Project 1 : GuardianAI: Fraud Detection System
1. System Architecture & Workflow
The system follows a modular pipeline architecture. Each stage is isolated to ensure that data cleaning, machine learning, and AI explanations remain independent and maintainable.
The Workflow Sequence:
1.	Ingestion: The app.py triggers the run_pipeline function, loading the bank_transactions_data_2.csv.
2.	Preprocessing: Data is cleaned (duplicates and nulls removed) and formatted.
3.	Feature Engineering: Raw columns are transformed into a numerical matrix.
4.	Inference: The Isolation Forest model scans the matrix and flags anomalies.
5.	Contextualization: When a user selects a flagged row, the Gemini 1.5 Flash model analyzes the metadata to provide a human-readable reason.
________________________________________
2. Model Logic: Isolation Forest
Unlike traditional supervised learning that learns what "fraud" looks like from labeled examples, GuardianAI uses Isolation Forest, an unsupervised anomaly detection algorithm.
How it works in this project:
•	Isolation Principle: The algorithm "isolates" observations by randomly selecting a feature and then randomly selecting a split value between the maximum and minimum values of the selected feature.
•	The Logic: Fraudulent transactions are usually "few and different." Because they have extreme values (e.g., very high login attempts or unusual transaction amounts), they require fewer random splits to be isolated into a leaf node.
•	Anomaly Score: Transactions that are isolated quickly (short path length in the trees) are assigned a score of -1 (Anomaly). Normal transactions that are crowded together take many more splits to isolate and are scored 1 (Normal).
________________________________________
3. Data Processing & Feature Selection
The model doesn't "look" at names or IDs; it looks at behavior. We transform your raw bank data into these key features:
•	TransactionAmount: Large outliers are often suspicious.
•	LoginAttempts: Multiple failed logins followed by a transfer suggest a brute-force attack.
•	TransactionDuration: Extremely fast transactions can indicate automated bot scripts.
•	AccountBalance: High-value transfers from low-balance accounts are flagged.
•	Temporal Features (Hour/Day): We extract the hour from the TransactionDate to identify "vampire" transactions (e.g., high-value transfers at 3:00 AM).
________________________________________
4. GenAI Explanation Logic
The final layer of the project uses the Google GenAI (Gemini) framework to bridge the gap between "Machine Logic" and "Human Understanding."
The Prompt Engineering Strategy:
When a transaction is flagged, we send a structured prompt to Gemini:
1.	Role: We define Gemini as a "Fraud Detection Expert."
2.	Data: We provide the full context (Location, DeviceID, Channel, Occupation).
3.	Task: Gemini is asked to look for correlations the machine found.
o	Example: If the machine flagged a row with 5 login attempts and a "Student" occupation with a $1,900 transfer, Gemini explains that "The high number of login attempts combined with a transaction amount exceeding typical student spending patterns suggests an account takeover."
________________________________________
5. Technical Stack
Component	Technology
Interface	Streamlit (Python-based Web Framework)
Data Handling	Pandas & NumPy
Machine Learning	Scikit-Learn (Isolation Forest)
Generative AI	Google GenAI SDK (Gemini 1.5 Flash)
Visualizations	Matplotlib & Seaborn


Workflow:
Data → Preprocessing → ML → Anomaly Detection → GenAI Explanation → Dashboard