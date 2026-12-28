---
title: "39.5. Règles et droits"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="rules.html">Système de règles</a></span> » <span class="breadcrumb-node">Règles et droits</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/rules-privileges.html">17</a> / <a href="../16/rules-privileges.html">16</a> / <a href="../15/rules-privileges.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="rules-update.html" title="39.4. Règles sur insert, update et
   delete"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 39.4. Règles sur insert, update et
   delete</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="rules.html" title="Chapitre 39. Système de règles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/rules-privileges.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="rules-status.html" title="39.6. Règles et statut de commande">39.6. Règles et statut de commande <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 39\.5\. Règles et droits { id="RULES-PRIVILEGES" }

<div class="pgContent"><a id="id-1.8.6.10.2" class="indexterm"></a><a id="id-1.8.6.10.3" class="indexterm"></a><p>
   À cause de la réécriture des requêtes par le système de règles de
   <span class="productname">PostgreSQL</span>, d'autres tables/vues que celles
   utilisées dans la requête originale pourraient être accédées. Lorsque des
   règles de mise à jour sont utilisées, ceci peut inclure des droits
   d'écriture sur les tables.
  </p><p>
   Les règles de réécriture n'ont pas de propriétaire séparé. Le propriétaire
   d'une relation (table ou vue) est automatiquement le propriétaire des règles
   de réécriture qui lui sont définies. Le système de règles de
   <span class="productname">PostgreSQL</span> modifie le comportement du système de
   contrôle d'accès par défaut.  Avec l'exception des règles
   <code class="literal">SELECT</code> associées aux vues en mode <span class="foreignphrase"><em class="foreignphrase">security
   invoker</em></span> (voir <a class="link" href="sql-createview.html" title="CREATE VIEW"><code class="command">CREATE
   VIEW</code></a>), toutes les relations utilisées pour la vérification
   des règles sont vérifiées de nouveau avec les droits du propriétaire de la
   règle, et non pas avec ceux de l'utilisateur ayant appelé la règle. Ceci
   signifie que, sauf pour les vues en mode <span class="foreignphrase"><em class="foreignphrase">security
   invoker</em></span>, les utilisateurs ont seulement besoin des droits
   pour les tables/vues qui sont explicitement nommées dans leur requêtes.
  </p><p>
   Par exemple : un utilisateur a une liste de numéros de téléphone dont
   certains sont privés, les autres étant d'intérêt pour l'assistant du
   bureau. Il peut construire de cette façon :

   </p></div>

```sql
CREATE TABLE phone_data (person text, phone text, private boolean);
CREATE VIEW phone_number AS
    SELECT person, CASE WHEN NOT private THEN phone END AS phone
    FROM phone_data;
GRANT SELECT ON phone_number TO assistant;
   
```

<div class="pgContent"><p>

   Personne en dehors de cet utilisateur (et les superutilisateurs de la base de
   données) ne peut
   accéder à la table <code class="literal">phone_data</code>. Mais, à cause du
   <code class="command">grant</code>, l'assistant peut lancer un <code class="command">select</code>
   sur la vue <code class="literal">phone_number</code>. Le système de règles réécrira le
   <code class="command">select</code> sur <code class="literal">phone_number</code> en un
   <code class="command">select</code> sur <code class="literal">phone_data</code>. Comme l'utilisateur est le
   propriétaire de <code class="literal">phone_number</code> et du coup le propriétaire de la
   règle, le droit de lecture de <code class="literal">phone_data</code> est maintenant vérifié
   avec ses propres privilèges et la requête est autorisée. La vérification de
   l'accès à <code class="literal">phone_number</code> est aussi réalisée mais ceci est fait
   avec l'utilisateur appelant, donc personne sauf l'utilisateur et l'assistant
   ne peut l'utiliser.
  </p><p>
   Les droits sont vérifiés règle par règle. Donc, l'assistant est
   actuellement le seul à pouvoir voir les numéros de téléphone publiques.
   Mais l'assistant peut configurer une autre vue et autoriser l'accès au
   public. Du coup, tout le monde peut voir les données de
   <code class="literal">phone_number</code> via la vue de l'assistant. Ce que l'assistant
   ne peut pas faire est de créer une vue qui accède directement à
   <code class="literal">phone_data</code> (en fait, il le peut mais cela ne fonctionnera pas car
   tous les accès seront refusés lors de la vérification des droits). Dès que
   l'utilisateur s'en rendra compte, du fait que l'assistant a ouvert la vue
   <code class="literal">phone_number</code> à tout le monde, il peut révoquer son accès.
   Immédiatement, tous les accès de la vue de l'assistant échoueront.
  </p><p>
   Il pourrait être dit que cette vérification règle par règle est une brèche
   de sécurité mais ce n'est pas le cas. Si cela ne fonctionne pas de cette
   façon, l'assistant pourrait copier une table avec les mêmes colonnes que
   <code class="literal">phone_number</code> et y copier les données une fois par jour. Du coup,
   ce sont ces propres données et il peut accorder l'accès à tout le monde si
   il le souhaite. Une commande <code class="command">grant</code> signifie <span class="quote">« <span class="quote">j'ai
    confiance en vous</span> »</span>. Si quelqu'un en qui vous avez confiance se
   comporte ainsi, il est temps d'y réfléchir et d'utiliser
   <code class="command">revoke</code>.
  </p><p>
   Notez que, bien que les vues puissent être utilisées pour cacher le
   contenu de certaines colonnes en utilisant la technique montrée ci-dessus,
   elles ne peuvent pas être utilisées de manière fiable pour cacher des
   données dans des lignes invisibles sauf si le drapeau
   <code class="literal">security_barrier</code> a été initialisé. Par exemple, la vue
   suivante n'est pas sécurisée :
   </p></div>

```sql
CREATE VIEW phone_number AS
    SELECT person, phone FROM phone_data WHERE phone NOT LIKE '412%';
   
```

<div class="pgContent"><p>
   Cette vue peut sembler sécurisée car le système de règles va réécrire tout
   <code class="command">SELECT</code> à partir de <code class="literal">phone_number</code> dans
   un <code class="command">SELECT</code> à partir de <code class="literal">phone_data</code> et
   ajouter la qualification permettant de filter les enregistrements dont la
   colonne <code class="literal">phone</code> ne commence pas par 412. Mais si
   l'utilisateur peut créer ses propres fonctions, il n'est pas difficile de
   convaincre le planificateur d'exécuter la fonction définie par
   l'utilisateur avant l'expression <code class="function">NOT LIKE</code>.
   </p></div>

```sql
CREATE FUNCTION tricky(text, text) RETURNS bool AS $$
BEGIN
    RAISE NOTICE '% => %', $1, $2;
    RETURN true;
END
$$ LANGUAGE plpgsql COST 0.0000000000000000000001;

SELECT * FROM phone_number WHERE tricky(person, phone);
```

<div class="pgContent"><p>
    Chaque personne et chaque numéro de téléphone de la table
    <code class="literal">phone_data</code> sera affiché dans un
    <code class="literal">NOTICE</code> car le planificateur choisira d'exécuter la
    procédure <code class="function">tricky</code> avant le <code class="function">NOT
    LIKE</code> car elle est moins coûteuse. Même si l'utilisateur ne peut
    pas définir des nouvelles fonctions, les fonctions internes peuvent être
    utilisées pour des attaques similaires. (Par exemple, la plupart des fonctions de
    conversions affichent les valeurs en entrée dans le message d'erreur qu'elles
    fournissent.)
</p><p>
    Des considérations similaires s'appliquent aussi aux règles de mise à jour. Dans les
    exemples de la section précédente, le propriétaire des tables de la base de
    données d'exemple pourrait accorder les droits <code class="literal">select</code>,
    <code class="literal">insert</code>, <code class="literal">update</code> et <code class="literal">delete</code> sur la vue
    <code class="literal">lacet</code> à quelqu'un d'autre mais seulement <code class="literal">select</code>
    sur <code class="literal">lacet_log</code>. L'action de la règle pourrait écrire des
    entrées de trace qui seraient toujours exécutées avec succès et que l'autre
    utilisateur pourrait voir. Mais il ne peut pas créer de fausses entrées, pas
    plus qu'il ne peut manipuler ou supprimer celles qui existent. Dans ce cas,
    il n'existe pas de possibilité de subvertir les règles en convainquant le
    planificateur de modifier l'ordre des opérations car la seule règle qui fait
    référence à <code class="literal">shoelace_log</code> est un <code class="literal">INSERT</code>
    non qualifié. Ceci pourrait ne plus être vrai dans les scénarios complexes.
</p><p>
    Lorsqu'il est nécessaire qu'une vue fournisse une sécurité au niveau des
    lignes, l'attribut <code class="literal">security_barrier</code> doit être appliqué
    à la vue. Ceci empêche des fonctions et des opérateurs choisis spécialement
    de voir des valeurs de lignes jusqu'à ce que la vue ait fait son travail.
    Par exemple, si la vue montrée ci-dessus a été créée ainsi, elle serait
    sécurisée :
</p></div>

```sql
CREATE VIEW phone_number WITH (security_barrier) AS
    SELECT person, phone FROM phone_data WHERE phone NOT LIKE '412%';
   
```

<div class="pgContent"><p>
   Les vues créées avec l'attribut <code class="literal">security_barrier</code> peuvent
   avoir de bien pires performances que les vues créées sans cette option.
   En général, il n'y a pas de moyen de l'éviter : le plan le plus rapide
   doit être éviter si cela compromet la sécurité. Pour cette raison, cette
   option n'est pas activée par défaut.
  </p><p>
   Le planificateur de requêtes a plus de flexibilité lorsqu'il s'occupe de
   fonctions qui n'ont pas d'effets de bord. Ces fonctions sont qualifiées
   de <code class="literal">LEAKPROOF</code> et incluent de nombreux opérateurs simples fréquemment
   utilisés, comme les opérateurs d'égalité. Le planificateur de requêtes
   peut en tout sécurité permettre à de telles fonctions d'être évaluées
   à tout moment dans l'exécution de la requête car les appeler sur des lignes
   invisibles à l'utilisateur ne pourra pas faire transpirer ces informations
   sur les lignes invisibles. De plus, les fonctions qui ne prennent pas
   d'arguments ou à qui aucun argument n'est passé à partir de la vue
   disposant de l'option security_barrier n'ont pas besoin d'être marquées
   <code class="literal">LEAKPROOF</code> pour être exécutées avant car elles ne
   reçoivent jamais des données de la vue. En contraste complet, une fonction
   qui peut envoyer des erreurs dépendant des valeurs reçues en argument
   (comme les fonctions qui renvoient une erreur dans le cas d'un dépassement
   de capacité ou de division par zéro) ne sont pas
   <code class="literal">LEAKPROOF</code>, et risquent de fournir des informations sur
   les lignes invisibles si elles sont exécutées avant que la vue ne les
   filtre.
  </p><p>
   Par exemple, un parcours d'index ne peut pas être utilisé pour des requêtes
   sur des vues avec barrière de sécurité (ou des tables avec des politiques de
   sécurité au niveau ligne) si un opérateur utilisé dans la clause
   <code class="literal">WHERE</code> est associé avec la famille d'opérateur de l'index
   mais que la fonction sous-jacente n'est pas marquée
   <code class="literal">LEAKPROOF</code>. La méta-commande <code class="command"><a class="link" href="app-psql.html#APP-PSQL-META-COMMAND-DAO">\dAo+</a></code> de <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a> est utile pour lister les familles d'opérateurs et
   déterminer lequel de ces opérateurs est marqué
   <span class="foreignphrase"><em class="foreignphrase">leakproof</em></span>.
  </p><p>
   Il est important de comprendre que, même une vue créée avec l'option
   <code class="literal">security_barrier</code> est supposée être sécurisée dans le
   sens où le contenu de lignes invisibles ne sera pas passé à des fonctions
   supposées non sécurisées. L'utilisateur pourrait bien avoir d'autres moyens
   pour accéder aux données non vues ; par exemple, ils peuvent voir le
   plan d'exécution en utilisant <code class="command">EXPLAIN</code> ou mesurer la durée
   d'exécution de requêtes sur la vue. Un attaquant pourrait être capable
   de deviner certaines informations comme la quantité de données invisibles,
   voire obtenir des informations sur la distribution des données ou les valeurs
   les plus communes (ces informations affectent la durée d'exécution de la
   requête ; ou même, comme elles font partie des statistiques de
   l'optimiseur, du choix du plan). Si ces types d'attaques vous posent
   problème, il est alors déconseillé de donner l'accès aux données.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="rules-update.html" title="39.4. Règles sur insert, update et
   delete"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 39.4. Règles sur insert, update et
   delete</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="rules.html" title="Chapitre 39. Système de règles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/rules-privileges.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="rules-status.html" title="39.6. Règles et statut de commande">39.6. Règles et statut de commande <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/rules-privileges.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/rules.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
