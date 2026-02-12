group "default" {
  targets = ["order-service","payment-service", "inventory-service","notification-service" ]
}

target "order-service" {
  context    = "."
  dockerfile = "order/Dockerfile"
  tags       = ["order-service:v1"]
}

target "payment-service" {
  context    = "."
  dockerfile = "payment/Dockerfile"
  tags       = ["payment-service:v1"]
}

target "inventory-service" {
  context    = "."
  dockerfile = "inventory/Dockerfile"
  tags       = ["inventory-service:v1"]
}


target "notification-service" {
  context    = "."
  dockerfile = "notification/Dockerfile"
  tags       = ["notification-service:v1"]
}
