pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '20'))
    }

    environment {
        IMAGE_NAME = 'jenkins-demo'
        IMAGE_TAG = "${env.BUILD_NUMBER}"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Validate') {
            steps {
                sh 'python3 --version'
                sh 'docker --version'
            }
        }

        stage('Install and Test') {
            steps {
                sh 'python3 -m pip install --user -r app/requirements.txt'
                sh 'python3 -m unittest discover -s app/tests -v'
            }
        }

        stage('Build Container') {
            steps {
                sh 'docker build --pull -t ${IMAGE_NAME}:${IMAGE_TAG} .'
            }
        }

        stage('Publish Image') {
            when {
                allOf {
                    branch 'main'
                    expression { return env.REGISTRY_URL?.trim() }
                }
            }
            steps {
                withCredentials([usernamePassword(
                    credentialsId: 'registry-credentials',
                    usernameVariable: 'REGISTRY_USER',
                    passwordVariable: 'REGISTRY_PASSWORD'
                )]) {
                    sh '''
                        set +x
                        echo "$REGISTRY_PASSWORD" | docker login "$REGISTRY_URL" \
                          --username "$REGISTRY_USER" --password-stdin
                        docker tag "$IMAGE_NAME:$IMAGE_TAG" "$REGISTRY_URL/$IMAGE_NAME:$IMAGE_TAG"
                        docker push "$REGISTRY_URL/$IMAGE_NAME:$IMAGE_TAG"
                        docker logout "$REGISTRY_URL"
                    '''
                }
            }
        }

        stage('Deployment Gate') {
            when {
                allOf {
                    branch 'main'
                    environment name: 'DEPLOY_ENABLED', value: 'true'
                }
            }
            steps {
                input message: 'Approve deployment to the configured target?', ok: 'Deploy'
                echo 'Connect your environment-specific deployment command here.'
            }
        }
    }

    post {
        always {
            echo "Pipeline completed: ${currentBuild.currentResult}"
        }
        failure {
            echo 'Inspect the failed stage and test output before retrying.'
        }
    }
}
