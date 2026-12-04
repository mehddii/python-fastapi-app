# TP6 — Déploiement continu sur OpenShift

## Réponses aux questions

### Q1

Un cluster `kind` créé dans un job GitHub Actions disparaît avec le runner à la fin du job. Il ne fournit donc ni application persistante ni URL publique durable permettant d'observer les déploiements successifs.

### Q2

Le kubeconfig contient un jeton d'authentification et doit rester masqué et limité à l'environnement `production`. Un secret GitHub chiffre et masque une valeur sensible, tandis qu'une variable sert aux données non sensibles, comme le nom du namespace.

### Q3

Docker peut réutiliser la couche d'installation tant que `requirements.txt` ne change pas. Une modification fréquente du code n'oblige donc pas à télécharger et réinstaller toutes les dépendances.

### Q4

Un processus non-root limite les dégâts possibles en cas de compromission. OpenShift applique des politiques de sécurité strictes et exécute normalement les conteneurs avec un UID non privilégié arbitraire.

### Q5

Le job `Kubernetes manifests validate` arrête la CI. Détecter l'erreur avant le CD évite une modification partielle du cluster et donne un retour plus rapide et plus sûr.

### Q6

`ref: ${{ github.event.workflow_run.head_sha }}` récupère exactement le commit validé par la CI. Sans ce `ref`, un second push pourrait faire construire une version différente de celle qui a été testée.

### Q7

Le tag SHA est immuable et relie sans ambiguïté une image à un commit, ce qui facilite l'audit et le rollback. `latest` reste seulement un alias pratique et mutable.

### Q8

L'étape ayant `id: meta` écrit `sha_short` dans `$GITHUB_OUTPUT`. Le job l'expose ensuite dans `outputs`, et les jobs dépendants le lisent avec `needs.docker-build-push.outputs.image_tag`.

### Q9

`terraform validate` contrôle localement la syntaxe et la cohérence de la configuration. `terraform plan` compare la configuration au state et aux ressources réelles ; il a donc besoin du kubeconfig et d'un accès au cluster.

### Q10

Un runner non interactif ne peut pas répondre à la confirmation de `terraform apply`, d'où `-auto-approve`. Le garde-fou est de produire d'abord un plan enregistré avec `-out=tfplan`, puis d'appliquer exactement ce fichier.

### Q11

Sans state persistant, le second runner ne sait pas que la ConfigMap existe et tente de la recréer, ce que l'API refuse. Le state mémorise l'identité et les attributs des ressources gérées ainsi que leur correspondance avec la configuration Terraform.

### Q12

Le state est stocké dans un Secret Kubernetes du namespace OpenShift grâce au backend `kubernetes`. Il peut contenir des données sensibles et des détails d'infrastructure ; il ne doit donc jamais être versionné, d'où les exclusions `*.tfstate*` du `.gitignore`.

### Q13

La `readinessProbe` décide si un pod peut recevoir du trafic ; la `livenessProbe` décide s'il doit être redémarré. C'est la readiness probe qui protège les utilisateurs d'un pod défectueux pendant une mise à jour.

### Q14

`maxUnavailable: 0` interdit de réduire le nombre de pods disponibles pendant le rolling update. Les anciens pods prêts restent donc en service jusqu'à ce que les nouveaux soient prêts.

### Q15

Le job doit attendre Terraform, mais il déclare aussi directement `docker-build-push` afin d'accéder à son output avec `needs.docker-build-push.outputs.image_tag`. Les dépendances transitives ne rendent pas automatiquement leurs outputs accessibles.

### Q16

Le Service fournit une adresse interne stable et répartit le trafic vers les pods. La Route expose ce Service publiquement avec un nom d'hôte et TLS ; les deux relient donc Internet à un ensemble de pods changeants.

### Q17

La première Route ne déclarait aucun TLS : le routeur savait servir HTTP, mais pas HTTPS pour cette route. La santé des pods était indépendante de cette configuration d'entrée.

### Q18

Le déclencheur `workflow_run` lance le workflow CD dès que la CI se termine, même en échec. La condition `if: ${{ github.event.workflow_run.conclusion == 'success' }}` ignore ensuite les jobs et empêche tout déploiement.

### Q19

Les variables de la ConfigMap sont injectées au démarrage du conteneur et Pydantic les lit lors de l'import de l'application. Les pods déjà lancés conservent donc les anciennes valeurs jusqu'à leur remplacement.

### Q20

Si aucun nouveau pod ne devient prêt avant le délai, `kubectl rollout status` échoue et le job devient rouge ; l'étape de rollback restaure la révision précédente. Les anciens pods prêts continuent de servir grâce à `maxUnavailable: 0` et à la readiness probe.

### Q21

`oc rollout undo` corrige seulement l'état actuel du cluster ; la faute reste dans l'historique Git et serait redéployée. Il faut aussi annuler ou corriger le commit fautif dans Git, puis pousser cette correction.

## Preuves d'exécution

Les valeurs du déploiement OpenShift, le tableau avant/après et les liens des runs seront ajoutés ici après l'exécution complète du pipeline.
