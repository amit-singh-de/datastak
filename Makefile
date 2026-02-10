.PHONY: up-all up-local up-streaming down wait-streaming status up-%

NAMESPACE := datastak
SERVICES := order payment inventory notification

# Bring up services without waiting (for local dev when streaming is already running)
up-local:
	kubectl create namespace $(NAMESPACE)
	kubectl apply -f services/order/k8s/configmap.yaml
	$(MAKE) up-streaming up-payment up-inventory up-notification
# Bring up everything with proper sequencing
up-all: up-streaming wait-streaming $(addprefix up-,$(SERVICES))

# Wait for Redpanda to be ready
wait-streaming:
	kubectl wait --for=condition=ready pod -l app=redpanda -n $(NAMESPACE) --timeout=300s

# Streaming infrastructure
up-streaming:
	kubectl apply -f streaming/redpanda.yaml

# Pattern rule for services
up-%:
	kubectl apply -f services/$*/k8s/configmap.yaml
	kubectl apply -f services/$*/k8s/deployment.yaml

# Tear everything down
down:
	-kubectl delete -f services/order/k8s/configmap.yaml
	-kubectl delete -f services/order/k8s/deployment.yaml
	-kubectl delete -f services/payment/k8s/configmap.yaml
	-kubectl delete -f services/payment/k8s/deployment.yaml
	-kubectl delete -f services/inventory/k8s/configmap.yaml
	-kubectl delete -f services/inventory/k8s/deployment.yaml
	-kubectl delete -f services/notification/k8s/configmap.yaml
	-kubectl delete -f services/notification/k8s/deployment.yaml
	-kubectl delete -f streaming/redpanda.yaml

# Restart a specific service (usage: make restart-order)
restart-%:
	kubectl rollout restart deployment/$*-service -n $(NAMESPACE)

# View logs for a service (usage: make logs-order)
logs-%:
	kubectl logs -l app=$* -n $(NAMESPACE) --tail=100 -f

pf-local:
	kubectl port-forward svc/redpanda-service -n datastak 19092:19092
pf:
	kubectl port-forward svc/redpanda-service -n datastak 9092:9092
# Check status of all pods
status:
	kubectl get pods -n $(NAMESPACE)
