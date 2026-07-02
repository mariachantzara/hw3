# Agentic AI Assistant

## Περιγραφή έργου

Η παρούσα εργασία υλοποιεί έναν **Agentic AI Assistant** χρησιμοποιώντας τα **LangGraph** και **LangChain**.

Στόχος του συστήματος είναι να απαντά σε διαφορετικού τύπου ερωτήματα, δρομολογώντας (routing) κάθε ερώτηση στον κατάλληλο εξειδικευμένο agent.

Αντί να χρησιμοποιείται ένα μόνο Large Language Model (LLM) για όλες τις εργασίες, το σύστημα αναγνωρίζει αρχικά το είδος της ερώτησης και επιλέγει αυτόματα έναν από τους διαθέσιμους agents:

- **RAG Agent**
- **SQL Agent**
- **Search Agent**
- **General Agent**

Με αυτόν τον τρόπο επιτυγχάνεται καλύτερη οργάνωση του συστήματος, μεγαλύτερη επεκτασιμότητα και δυνατότητα αξιοποίησης πολλαπλών πηγών πληροφορίας.

## Χαρακτηριστικά του συστήματος

Το σύστημα υποστηρίζει τέσσερις διαφορετικούς agents.

### RAG Agent

Αναζητά σχετικές πληροφορίες από την τοπική βάση γνώσης (Knowledge Base) χρησιμοποιώντας Retrieval-Augmented Generation (RAG) και ChromaDB.

### SQL Agent

Μετατρέπει ερωτήσεις φυσικής γλώσσας σε SQL queries, εκτελεί το αντίστοιχο query στη βάση SQLite και επιστρέφει το αποτέλεσμα.

### Search Agent

Χρησιμοποιεί το Tavily Search API για αναζήτηση πληροφοριών στο διαδίκτυο και συνοψίζει τα αποτελέσματα με το Gemini.

### General Agent

Απαντά γενικές ερωτήσεις που δεν απαιτούν πρόσβαση στη βάση γνώσης, στη βάση δεδομένων ή στο διαδίκτυο.

---

# System Overview

Το σύστημα βασίζεται στο **LangGraph** και αποτελείται από πέντε βασικούς κόμβους (nodes), οι οποίοι συνεργάζονται για την επεξεργασία κάθε ερώτησης του χρήστη.

Η ροή εκτέλεσης ξεκινά από τον **Router**, ο οποίος αναλύει την ερώτηση και αποφασίζει ποιος agent είναι καταλληλότερος για να την απαντήσει. Ανάλογα με το αποτέλεσμα της ταξινόμησης, η εκτέλεση συνεχίζεται σε έναν από τους παρακάτω agents:

- **RAG Agent** για ερωτήσεις που απαιτούν πληροφορίες από τη βάση γνώσης.
- **SQL Agent** για ερωτήσεις που αφορούν τη βάση δεδομένων SQLite.
- **Search Agent** για ερωτήσεις που απαιτούν αναζήτηση στο διαδίκτυο μέσω του Tavily Search API.
- **General Agent** για γενικές ερωτήσεις που μπορούν να απαντηθούν απευθείας από το Large Language Model.

Μετά την ολοκλήρωση της επεξεργασίας, ο επιλεγμένος agent επιστρέφει την τελική απάντηση στον χρήστη.

Η αρχιτεκτονική του συστήματος παρουσιάζεται στο παρακάτω διάγραμμα.

![LangGraph Workflow](results/graph.png)

## Περιγραφή των nodes

### Router

Ο Router αποτελεί το σημείο εισόδου του συστήματος. Χρησιμοποιεί το Google Gemini για να ταξινομήσει την ερώτηση του χρήστη σε μία από τις τέσσερις διαθέσιμες κατηγορίες (**rag**, **sql**, **search**, **general**) και να τη δρομολογήσει στον κατάλληλο agent.

### RAG Agent

Ο RAG Agent χρησιμοποιεί Retrieval-Augmented Generation. Αρχικά αναζητά σχετικά έγγραφα στη βάση γνώσης ChromaDB και στη συνέχεια δημιουργεί την τελική απάντηση χρησιμοποιώντας το Google Gemini.

### SQL Agent

Ο SQL Agent μετατρέπει την ερώτηση φυσικής γλώσσας σε SQL query, εκτελεί το query στη βάση δεδομένων SQLite και επιστρέφει το αποτέλεσμα στον χρήστη.

### Search Agent

Ο Search Agent πραγματοποιεί αναζήτηση στο διαδίκτυο μέσω του Tavily Search API και χρησιμοποιεί το Google Gemini για να συνοψίσει τις πληροφορίες που ανακτήθηκαν.

### General Agent

Ο General Agent χρησιμοποιείται για γενικές ερωτήσεις που δεν απαιτούν πρόσβαση ούτε στη βάση γνώσης ούτε στη βάση δεδομένων ούτε στο διαδίκτυο. Η απάντηση παράγεται απευθείας από το Google Gemini.

# Setup Instructions

Για την εκτέλεση του project απαιτείται η εγκατάσταση των απαραίτητων βιβλιοθηκών Python, η ρύθμιση των API keys, η δημιουργία της βάσης γνώσης (ChromaDB) και η δημιουργία της βάσης δεδομένων SQLite.

## 1. Εγκατάσταση των dependencies

Αρχικά εγκαθίστανται όλες οι απαιτούμενες βιβλιοθήκες μέσω του αρχείου `requirements.txt`.

```bash
pip install -r requirements.txt
```

## 2. Ρύθμιση των API Keys

Το project χρησιμοποιεί δύο εξωτερικά APIs:

- Google Gemini API
- Tavily Search API

Δημιουργήστε ένα αρχείο `.env` στον κεντρικό φάκελο του project με το παρακάτω περιεχόμενο:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Το αρχείο `.env.example` παρέχεται ως πρότυπο χωρίς πραγματικά API keys.

## 3. Δημιουργία της ChromaDB

Η βάση γνώσης δημιουργείται από τα έγγραφα που βρίσκονται στον φάκελο `data/knowledge_base`.

Κατά την πρώτη εκτέλεση του Retrieval Tool δημιουργείται αυτόματα η βάση ChromaDB στον φάκελο `chroma_db/`.

## 4. Δημιουργία της SQLite Database

Η SQLite βάση δεδομένων δημιουργείται εκτελώντας το αρχείο:

```bash
python data/create_database.py
```

Το script δημιουργεί το αρχείο `database.db`, το οποίο χρησιμοποιείται από τον SQL Agent.

# How to Run

Αφού ολοκληρωθεί η εγκατάσταση των απαιτούμενων βιβλιοθηκών και η ρύθμιση των API keys, το project μπορεί να εκτελεστεί με τους παρακάτω τρόπους.

## Εκτέλεση του Agentic AI Assistant

Η κύρια εφαρμογή εκτελείται μέσω του αρχείου `main.py`.

```bash
python main.py
```

Μετά την εκτέλεση εμφανίζεται ένα διαδραστικό περιβάλλον στο οποίο ο χρήστης μπορεί να εισάγει ερωτήσεις. Το σύστημα επιλέγει αυτόματα τον κατάλληλο agent και επιστρέφει την απάντηση.

Παράδειγμα:

```text
Your question: What is bounce rate?

Answer:
...
```

Η εφαρμογή τερματίζεται πληκτρολογώντας:

```text
exit
```

## Εκτέλεση του LangGraph

Για την εκτέλεση του LangGraph και την εμφάνιση των προκαθορισμένων παραδειγμάτων μπορεί να χρησιμοποιηθεί η εντολή:

```bash
python -m src.graph
```

Κατά την εκτέλεση δημιουργείται επίσης το διάγραμμα του LangGraph, το οποίο αποθηκεύεται στον φάκελο:

```text
results/graph.png
```

## Εκτέλεση μεμονωμένων modules

Για δοκιμή κάθε επιμέρους component μπορούν να χρησιμοποιηθούν οι παρακάτω εντολές:

```bash
python -m src.router
```

```bash
python -m src.agents.rag_agent
```

```bash
python -m src.agents.sql_agent
```

```bash
python -m src.agents.search_agent
```

```bash
python -m src.agents.general_agent
```
# Knowledge Base

Η βάση γνώσης (Knowledge Base) του συστήματος αφορά τον τομέα του **ηλεκτρονικού εμπορίου (e-commerce)** και της **ανάλυσης της συμπεριφοράς των χρηστών σε ηλεκτρονικά καταστήματα**.

Οι πληροφορίες που χρησιμοποιούνται από τον RAG Agent προέρχονται από μία συλλογή εγγράφων PDF, τα οποία αποθηκεύονται στον φάκελο:

```text
data/knowledge_base/
```

Η συλλογή περιλαμβάνει τα παρακάτω έγγραφα:

- `bounce_rate.pdf`
- `consumer_behaviour.pdf`
- `conversion_rate_optimization.pdf`
- `customer_experience.pdf`
- `customer_retention.pdf`
- `online_shopping.pdf`
- `recommender_systems.pdf`

Τα έγγραφα αυτά καλύπτουν έννοιες όπως:

- Bounce Rate
- Customer Behaviour
- Customer Experience
- Customer Retention
- Conversion Rate Optimization (CRO)
- Online Shopping
- Recommender Systems

Κατά την προεπεξεργασία, τα έγγραφα φορτώνονται, χωρίζονται σε μικρότερα τμήματα (chunks) και μετατρέπονται σε embeddings χρησιμοποιώντας το μοντέλο **Sentence Transformers**.

Στη συνέχεια, τα embeddings αποθηκεύονται στη βάση **ChromaDB**, επιτρέποντας στον RAG Agent να ανακτά τα πιο σχετικά αποσπάσματα για κάθε ερώτηση του χρήστη.

Με αυτόν τον τρόπο, οι απαντήσεις βασίζονται στο περιεχόμενο της τοπικής βάσης γνώσης και όχι αποκλειστικά στη γνώση του γλωσσικού μοντέλου.

# Database

Το project χρησιμοποιεί μία βάση δεδομένων **SQLite**, η οποία αξιοποιείται από τον **SQL Agent** για την απάντηση ερωτήσεων που αφορούν δεδομένα πελατών.

Η βάση δημιουργείται μέσω του αρχείου:

```text
data/create_database.py
```

και αποθηκεύεται ως:

```text
data/database.db
```

Το σχήμα (schema) της βάσης ορίζεται στο αρχείο:

```text
data/schema.sql
```

Ο SQL Agent λαμβάνει μία ερώτηση σε φυσική γλώσσα, χρησιμοποιεί το Google Gemini για να δημιουργήσει το κατάλληλο SQL query, εκτελεί το query στη βάση SQLite και επιστρέφει το αποτέλεσμα στον χρήστη.

## Παράδειγμα 1

**Ερώτηση**

```text
How many customers are in the database?
```

**Παραγόμενο SQL Query**

```sql
SELECT COUNT(customer_id)
FROM customers;
```

**Απάντηση**

```text
There are 20 customers in the database.
```

---

## Παράδειγμα 2

**Ερώτηση**

```text
List all customer names.
```

**Παραγόμενο SQL Query**

```sql
SELECT customer_name
FROM customers;
```

**Απάντηση**

Ο SQL Agent επιστρέφει τη λίστα με τα ονόματα των πελατών που είναι αποθηκευμένα στη βάση δεδομένων.

# Router Test Cases

Για την αξιολόγηση του Router χρησιμοποιήθηκαν ερωτήσεις διαφορετικού τύπου, ώστε να επιβεβαιωθεί ότι κάθε ερώτηση δρομολογείται στον κατάλληλο agent.

| Ερώτηση | Αναμενόμενο Route | Route που επέστρεψε ο Router |
|---------|-------------------|------------------------------|
| What is bounce rate? | RAG | RAG |
| Explain customer retention. | RAG | RAG |
| What are recommender systems? | RAG | RAG |
| How many customers are in the database? | SQL | SQL |
| List all customers. | SQL | SQL |
| What are the latest AI news? | Search | Search |
| What is the weather in Athens today? | Search | Search |
| Hello! | General | General |
| What is LangGraph? | General | General |
| Tell me a joke. | General | General |

Τα παραπάνω παραδείγματα δείχνουν ότι ο Router ταξινομεί σωστά τις ερωτήσεις και τις δρομολογεί στον κατάλληλο εξειδικευμένο agent.

# Project Structure

```
HW3
│
├── data/
├── chroma_db/
├── results/
├── src/
│   ├── agents/
│   ├── tools/
│   ├── graph.py
│   └── router.py
│
├── main.py
├── requirements.txt
├── .env.example
└── README.md
```