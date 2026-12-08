
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                echo 'Source code checked out from GitHub'
            }
        }

        stage('Environment Check') {
            steps {
                sh 'python3 --version || true'
                sh 'pip3 --version || true'
            }
        }

        stage('Build') {
            steps {
                echo 'Preparing Python application'
            }
        }

        stage('Test') {
            steps {
                echo 'Next: execute pytest'
            }
        }
    }
}
