pipeline {
    agent any

    environment {
        IMAGE_NAME = "devops-app"
        NEXUS = "192.168.56.12:8081"
    }

    stages {

        stage('Clone Code') {
            steps {
                git 'https://github.com/Sushilcodes101/pipeline-devops.git'
            }
        }

        stage('SonarQube Analysis') {
            steps {
                echo "Skipping SonarQube if not configured"
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t $IMAGE_NAME .'
            }
        }

        stage('Tag Image') {
            steps {
                sh 'docker tag $IMAGE_NAME $NEXUS/repository/docker-repo/$IMAGE_NAME:latest'
            }
        }

        stage('Push to Nexus') {
            steps {
                sh 'docker push $NEXUS/repository/docker-repo/$IMAGE_NAME:latest'
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                sh 'kubectl apply -f k8s.yaml'
            }
        }
    }

    post {
        success {
            echo "Success"
        }
        failure {
            echo "Failed"
        }
    }
}
