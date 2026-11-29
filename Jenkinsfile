
pipeline {
    agent any

    options {
        skipDefaultCheckout()
        timestamps()
        disableConcurrentBuilds()
    }

    parameters {
        string(
            name: 'EC2_HOST',
            defaultValue: '',
            description: 'Public IP or DNS of deployment EC2'
        )
    }

    environment {
        IMAGE_NAME = 'flask-cicd-app'
        EC2_USER = 'ubuntu'
        CONTAINER_NAME = 'flask-app'
    }

    stages {

        stage('Checkout Code') {
            steps {
                checkout scm
                echo 'Source code checked out successfully'
            }
        }

        stage('Install Dependencies and Test') {
            steps {
                sh '''
                    set -eu
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                    .venv/bin/pytest -v
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh '''
                    docker build -t ${IMAGE_NAME} .
                    docker images
                '''
            }
        }

        stage('Deploy to AWS EC2') {
            steps {
                script {
                    if (!params.EC2_HOST?.trim()) {
                        error('Please provide EC2_HOST')
                    }
                }

                sshagent(credentials: ['ec2-ssh-key']) {
                    sh '''
                        set -eu
                        set -o pipefail

                        echo "Transferring Docker image to EC2"

                        docker save ${IMAGE_NAME} | gzip | \
                        ssh ${EC2_USER}@${EC2_HOST} \
                        'gunzip | docker load'

                        echo "Starting application on EC2"

                        ssh ${EC2_USER}@${EC2_HOST} \
                        'docker rm -f flask-app >/dev/null 2>&1 || true'

                        ssh ${EC2_USER}@${EC2_HOST} \
                        'docker run -d \
                        --name flask-app \
                        --restart unless-stopped \
                        -p 127.0.0.1:5000:5000 \
                        flask-cicd-app'

                        echo "Deployment completed"
                    '''
                }
            }
        }

        stage('Verify Deployment') {
            steps {
                sshagent(credentials: ['ec2-ssh-key']) {
                    sh '''
                        ssh ${EC2_USER}@${EC2_HOST} \
                        'docker ps --filter name=flask-app'
                    '''
                }
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline completed successfully!'
        }

        failure {
            echo 'CI/CD Pipeline failed. Check the console output.'
        }
    }
}
