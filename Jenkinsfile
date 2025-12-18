pipeline {
  agent any

  stages {
    stage('Checkout') {
      steps {
        checkout scm
      }
    }

    stage('Build & Start (Compose)') {
      steps {
        sh '''
          docker-compose down || true
          docker-compose build
          docker-compose up -d
        '''
      }
    }

    stage('Health Check') {
      steps {
        sh '''
          sleep 5
          curl -f http://localhost:8000/health
        '''
      }
    }

    stage('Smoke Test CSV') {
      steps {
        sh '''
          curl -f -I http://localhost:8000/export/all.csv | head
        '''
      }
    }
  }

  post {
    always {
      sh 'docker-compose ps || true'
    }
    cleanup {
      sh 'docker-compose down || true'
    }
  }
}
