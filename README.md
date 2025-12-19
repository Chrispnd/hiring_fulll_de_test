## Intermediate Data Engineer test
### Context
A supermarket stores its transaction data in a relational database for further analysis. The transaction data is uploaded to the system as a CSV file multiple times per day. Each transaction has a unique `id`. As a data engineer, your task is to implement and maintain a pipeline to store the transaction data in the database.

### Elements
For the test, the following elements are provided:
- A sqlite database contains historical transactions data
- A csv file `retail_15_01_2022.csv` contains transaction data of 15/01/2022.
- The tax for all products is 20%.

### Requirements
#### Implement the ETL workflow
Your task is to implement the Python code to store the data from the CSV in the database.

As implementation is only half of the work for a Data Engineer, you're also asked to implement test cases to verify things work as expected. An example of test is provided in the file `test.py`. You need to complete it. Do not hesitate to add more relevant test cases.

#### Explore the data using SQL
After loading the data into the system, the stakeholder wants to extract some information. As a data engineer, you're in charge of the task. Please write the SQL query to answer the following questions:
- What is the number of transactions on 14/01/2022?
- What is the total amount, including tax, of all `SELL` transactions?
- Consider the product `Amazon Echo Dot`:
  - What is the balance (`SELL` - `BUY`) by date?
  - (Optional) What is the cumulated balance (`SELL` - `BUY`) by date?

#### Deployment (optional)
Of course, the workflow cannot run on the developer's machine, we need to deploy it and automate the process. Can you list the necessary elements of such a system ?

Necessary elements (my answer) :
- orchestration (Airflow ou cron job)
- monitoring
- environnement contenant les dépendances (machine ou conteneur Docker)
- Répertoire 'incoming_data' + un répertoire d'archive sur les fichiers traités (permet l'historisation et le retraitement si une erreur est survenue)

### Evaluation
We look into the following elements:
- The correctness of the solution
- The quality of the code
- Usage of good practices and modern Python
- For the deployment part: The way you reason to choose suitable components for the system 

### Mes réponses + Explication de ma démarche

Installation des dépendance :
pip install -r requirements.txt

"""
Pour des raisons de simplicité j'ai encodé en dur la connexion à la base ainsi que la table dans laquelle intégrer les données. Dans un environnemet de production standard,
cela doit être externalisé, et la variable table_name serait stockée dans un fichier de config afin de permettre une flexibillité du pipeline.

Par ailleurs, les fonctions de formatage des données devraient être dans un dossier à part pour une flexibilité accrue. Au vu du test, j'ai pris la décision de laisser le tout au même endroit, le pipeline étant assez simple dans sa conception et son évolution.

Gestion des ids en doublons :
Dans le pipeline actuel, pour éviter les doublons, nous récupérons les ids déjà intégrés dans la table et filtrons les lignes du CSV avant insertion. Cette méthode est stable
pour de petits volumes de données. Dans un contexte de production, voici l'approche que je recommanderais :
- Créer une clé primaire (PRIMARY KEY) sur notre table
- Introduire une méthode d'UPSERT sur ces doublons, permettant d'avoir la dernière donnée à jour dans la base, parfait en cas d'erreur sur un premier envoi par exemple.

PS : Le pipeline ici présent est pensé pour récupérer plusieurs fichiers, nous imaginons une récupération dans un répertoire prédéfini nomme 'incoming_data'.

Pour la partie test unitaire, le point critique que j'ai identifié est le calcul de la TVA, c'est pourquoi seul cette fonction est testée unitairement, le reste étant du formatage de colonnes.
Nous pourrions améliorer cela en récupérant le schéma de la table de destination et vérifier que les données que nous tentons d'intégrer respectent ou non ce format.

Mes réponses aux questions sur la partie SQL se trouvent dans le notebook 'sql_queries.ipynb'
"""

#### Pour le déploiement 

- orchestration (Airflow ou cron job)
- monitoring
- environnement contenant les dépendances (machine ou conteneur Docker)
- Répertoire 'incoming_data' + un répertoire d'archive sur les fichiers traités (permet l'historisation et le retraitement si une erreur est survenue)