terraform {
  required_providers {
    kubernetes = {
      source  = "hashicorp/kubernetes"
      version = "~> 2.30"
    }
  }
}

provider "kubernetes" {
  config_path = "~/.kube/config"
}

resource "kubernetes_namespace" "app_env" {
  metadata {
    name = "config-deployer-dev"
  }
}

resource "kubernetes_config_map" "app_config" {
  metadata {
    name      = "app-config"
    namespace = kubernetes_namespace.app_env.metadata[0].name
  }
  data = {
    "app-config.yaml" = file("${path.module}/../configs/dev/app-config.yaml")
  }
}

resource "kubernetes_deployment" "app" {
  metadata {
    name      = "config-deployer-app"
    namespace = kubernetes_namespace.app_env.metadata[0].name
  }
  spec {
    replicas = 1
    selector {
      match_labels = { app = "config-deployer" }
    }
    template {
      metadata {
        labels = { app = "config-deployer" }
      }
      spec {
        container {
          name  = "app"
          image = "config-deployer:latest"
          image_pull_policy = "IfNotPresent"
          port {
            container_port = 8080
          }
          env {
            name  = "APP_ENV"
            value = "dev"
          }
        }
      }
    }
  }
}
