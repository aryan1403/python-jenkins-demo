pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git 'https://github.com/your/repo.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                sh 'pytest --junitxml=test-report.xml'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t complex-python-ci .'
            }
        }

        stage('Run App Container') {
            steps {
                sh 'docker run -d -p 8000:8000 --name api complex-python-ci'
            }
        }
    }

    post {
        always {
            junit 'test-report.xml'
            sh 'docker rm -f api || true'
        }
    }
}
