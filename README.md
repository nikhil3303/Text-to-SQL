# LLM Internship: Text2SQL Application

### Getting Started
This repo contains two python notebook files ([database_creation.ipynb](database_creation.ipynb) and [model_retrain.ipynb](model_retrain.ipynb)), a .py script file(app.py) and a sqlite3 database file ([internship.db](internship.db)).
Dependencies for the application(saved trained model and tokenizer, checkpoints, JSON files and metadata in 'mlruns' and 'results' folders)
couldn't uploaded to to size constraints.

### Python notebook files
##### Database Creation
This notebook file has documentation for table creation, database creation and connection processes in the form of markdown headings and comments inside the [database_creation.ipynb](database_creation.ipynb) file.

##### Model creation
The finetuning of Google's T5 on the WikiSQL dataset is referenced from 'Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer(2020)' paper by Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang, Michael Matena, Yanqi Zhou, Wei Li, Peter J. Liu. The proposed method in this paper did not consider the table headers in the model training process which failed to properly acknowledge the column names of the table in our dataset when I tried to implement it. In my appoach, I tokenized a dictionary (whose format is given in the code comments) which trains the model to properly identify the name of the columns. The variant of Google's T5 transformer which was used is the T5-base model.

### Python script file
This script ([app.py](app.py) contains the streamlit library codes which calls the API to communicate with the streamlit interface, processes the text query, outputs the translated SQL query. As an additional functionality, the script also creates a new table (skips the step if this process is not running for the first time and the table already exists) called the 'QueryTable' which saves the previous queries, and the option to select from the previous queries is availabe in the dropdown menu in the streamlit interface. THE LOAD QUERY(BUTTON IN THE UI) IS ONLY FOR SELECTING THE PREVIOUSLY SAVED QUERY, FOR INPUTING A NEW QUERY TYPE INTO THE TEXT BOX AND PRESS ENTER. PRESSING THE LOAD QUERY BUTTON WILL NOT WORK FOR THIS CASE.

### Using the application
To use this application, first install streamlit CLI in the terminal (Since I'm using a conda environment, I used the anaconda prompt). Then cd into the python script file directory and run this command in the terminal:
```
streamlit run app.py
```
For the script to run, the model, the tokenizer, the database files should be in the same directory as the script

### Output
![Screenshot 2024-07-23 181602](https://github.com/user-attachments/assets/46f53706-1cfe-4d8a-a5f1-4163b7e2d11c)

### Citation

Paper reference
```
@article{2020t5,
  author  = {Colin Raffel and Noam Shazeer and Adam Roberts and Katherine Lee and Sharan Narang and Michael Matena and Yanqi Zhou and Wei Li and Peter J. Liu},
  title   = {Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer},
  journal = {Journal of Machine Learning Research},
  year    = {2020},
  volume  = {21},
  number  = {140},
  pages   = {1-67},
  url     = {http://jmlr.org/papers/v21/20-074.html}
}
```
<br>

Dataset reference
```
@article{zhongSeq2SQL2017,
  author    = {Victor Zhong and
               Caiming Xiong and
               Richard Socher},
  title     = {Seq2SQL: Generating Structured Queries from Natural Language using
               Reinforcement Learning},
  journal   = {CoRR},
  volume    = {abs/1709.00103},
  year      = {2017}
}
```
