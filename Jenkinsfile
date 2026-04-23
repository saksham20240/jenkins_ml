pipeline {
    agent any

    environment {
        PATH = "/home/${env.USER}/miniconda3/envs/ml_env/bin:/home/${env.USER}/miniconda3/bin:${env.PATH}"
    }

    stages {
        stage('Clone') {
            steps {
                git 'https://github.com/<your_username>/jenkins_ml.git'
            }
        }
        stage('Install') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }
        stage('Train') {
            steps {
                sh 'python train.py'
            }
        }
        stage('Test') {
            steps {
                sh 'python test.py'
            }
        }
        stage('Deploy') {
            steps {
                sh 'nohup python app.py &'
            }
        }
    }
}
