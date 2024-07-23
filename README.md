# LLM Internship: Text2SQL Application

### Getting Started
This repo contains two python notebook files(database_creation.ipynb and model_retrain.ipynb), a .py script file(app.py) and a sqlite3 database file (internship.db).
Dependencies for the application(saved trained model and tokenizer, checkpoints, JSON files and metadata in 'mlruns' and 'results' folders)
couldn't uploaded to to size constraints.

### Python notebook files
##### Database Creation
This notebook file has documentation for table creation, database creation and connection processes in the form of markdown headings and comments inside the database_creation.ipynb file.

##### Model creation
The finetuning of Google's T5 on the WikiSQL dataset is referenced from 'Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer(2020)' paper by Colin Raffel, Noam Shazeer, Adam Roberts, Katherine Lee, Sharan Narang, Michael Matena, Yanqi Zhou, Wei Li, Peter J. Liu 

### Output
![Screenshot 2024-07-23 181602](https://github.com/user-attachments/assets/46f53706-1cfe-4d8a-a5f1-4163b7e2d11c)

### Citation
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
