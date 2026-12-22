# Kubernetes Webapp Megajánlott beadandó feladat (WQQRM5)


# 1. A Feladat rövid leírása
Ez a feladat egy többrétegű webalkalmazás Kubernetes-re történő telepítését, skálázását (HPA), hibatűrését, frissítését és Helm chart alapú csomagolását használja.

## 2. Projekt struktúra

```text
.
├── app/                # Python Flask alkalmazás (server + load-generator mód)
├── k8s/                # Eredeti Kubernetes YAML manifestek
├── wqqrm5HW/           # Helm chart
│   ├── Chart.yaml
│   ├── values.yaml
│   └── templates/      # 8 Kubernetes erőforrás sablon (ConfigMap, Deployment, Service, HPA)
├── deploy.sh           # Egyszerűsített telepítő/frissítő shell script (Helm)
└── README.md
```

## Architektúra

Kliens → Nginx frontend (NodePort: 32190) → Python backend (ClusterIP: 6001) ← Python load-generator

## 3. Docker image készítése

mivel a jump-on nincsen docker, ezért én mindig lemásoltam az app mappát a gépemre és ott buildeltem és pusholtam a docker hub-ra ahonnan kesöbb le tudja az pullolni a Kubernetes, ha a Deployment YAML-ben/ values.yaml ben a jó image-t hivatkozom

```bash
scp -i .\kulcs.pem -r kube@130.127.132.205:~/wqqrm5-hf/app .
docker build -t molnard44/wqqrm5-app:2.1 .
docker push molnard44/wqqrm5-app:2.1
```
## 4. Kubernetes deployment

A Helm előtt a k8s mappában lévő yaml fájlokból dolgoztunk és ezeket kellett apply-olni.

kubectl create namespace wqqrm5
kubectl apply -f k8s/

## 5. Load generation

A load-generator-config ConfigMap (vagy values.yaml a Helm után) állítja a terhelést:

REQUEST_INTERVAL: kérések közti szünet
COMPUTE_DURATION: számítás hossza kérésenként
CONCURRENT_REQUESTS: párhuzamos kérések száma

## 6.Resource management

A request a minimum mennyiségű erőforrás amit a k8s biztosít az adott felhasznalonak, a limit pedig a max amit kaphat. CPU limit felett throttling történik, memória limit felett a konténer újraindul

## 7. HPA

A python-hpa a python-backend Deploymentet skálázza 2–5 replika között, 50% CPU célkitűzéssel (a requests-hez képest mérve).

## 8. Fault tolerance 

Pod törlésekor a Deployment automatikusan újat indít helyette, a Service pedig addig csak az egészséges Podokra irányítja a forgalmat.

## 9. Helm

Telepítés / frissítés és törlés egy parancsal:

./deploy.sh--TELEPÍTÉS

helm list -n wqqrm5--ELLENŐRZÉS

helm uninstall wqqrm5-release -n wqqrm5--TÖRLÉS de maga a namespace meg fog maradni.

## 10. a screenshotokat a dokumnetáció.pdf ben lehet megtalálni amit a korabbi feladatok tesztelésénél keszítettem, a sikeres működés dokumnetálásához. Ezt Teamsen csatoltam, de itt is elérhető a githubon a következő hivatkozásra kattintva: [dokumentáció_2_wqqrm5.pdf](./dokumentáció_2_wqqrm5.pdf)


