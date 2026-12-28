---
title: "39.7. Règles contre triggers"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="server-programming.html">Programmation serveur</a></span> » <span class="breadcrumb-link"><a href="rules.html">Système de règles</a></span> » <span class="breadcrumb-node">Règles contre triggers</span><div class="supported-versions">Supported Versions: <a href="../18/rules-triggers.html">18</a> / <strong>17</strong> / <a href="../16/rules-triggers.html">16</a> / <a href="../15/rules-triggers.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="rules-status.html" title="39.6. Règles et statut de commande"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 39.6. Règles et statut de commande</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="rules.html" title="Chapitre 39. Système de règles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/rules-triggers.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xplang.html" title="Chapitre 40. Langages de procédures">Chapitre 40. Langages de procédures <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 39\.7\. Règles contre triggers { id="RULES-TRIGGERS" }

<div class="pgContent"><a id="id-1.8.6.12.2" class="indexterm"></a><a id="id-1.8.6.12.3" class="indexterm"></a><p>
   Beaucoup de choses pouvant se faire avec des triggers peuvent aussi
   être implémentées en utilisant le système de règles de
   <span class="productname">PostgreSQL</span>. Un des points qui ne pourra pas être
   implémenté par les règles en certains types de contraintes, notamment les
   clés étrangères. Il est possible de placer une règle qualifiée qui réécrit
   une commande en <code class="literal">nothing</code> si la valeur d'une colonne n'apparaît
   pas dans l'autre table. Mais alors les données sont jetées et ce n'est pas
   une bonne idée. Si des vérifications de valeurs valides sont requises et
   dans le cas où il y a une erreur invalide, un message d'erreur devrait être
   généré et cela devra se faire avec un trigger.
  </p><p>
   Dans ce chapitre, nous avons ciblé l'utilisation des règles pour mettre à
   jour des vues. Tous les exemples de règles de mise à jour de ce chapitre
   peuvent aussi être implémentés en utilisant les triggers
   <code class="literal">INSTEAD OF</code> sur les vues. Écrire ce type de triggers
   est souvent plus facile qu'écrire des règles, tout particulièrement si
   une logique complexe est requise pour réaliser la mise à jour.
  </p><p>
   Pour les éléments qui peuvent être implémentés par les deux, ce qui sera le
   mieux dépend de l'utilisation de la base de données. Un trigger
   est exécuté une fois pour chaque ligne affectée. Une règle modifie la
   requête ou en génère une autre. Donc, si un grand nombre de lignes sont
   affectées pour une instruction, une règle lançant une commande supplémentaire
   sera certainement plus rapide qu'un trigger appelé pour chaque ligne et qui
   devra exécuter ces opérations autant de fois. Néanmoins, l'approche du
   trigger est conceptuellement plus simple que l'approche de la règle et est
   plus facile à utiliser pour les novices.
  </p><p>
   Ici, nous montrons un exemple où le choix d'une règle ou d'un trigger
   joue sur une situation. Voici les deux tables :

   </p></div>

```sql
CREATE TABLE ordinateur (
    nom_hote        text,    -- indexé
    constructeur    text     -- indexé
);

CREATE TABLE logiciel (
    logiciel        text,    -- indexé
    nom_hote        text     -- indexé
);
   
```

<div class="pgContent"><p>

   Les deux tables ont plusieurs milliers de lignes et les index sur
   <code class="structfield">nom_hote</code> sont uniques. La règle ou le trigger devrait
   implémenter une contrainte qui supprime les lignes de <code class="literal">logiciel</code>
   référençant un ordinateur supprimé. Le trigger utiliserait cette
   commande :

   </p></div>

```sql
DELETE FROM logiciel WHERE nom_hote = $1;
   
```

<div class="pgContent"><p>

   Comme le trigger est appelé pour chaque ligne individuelle supprimée à
   partir de <code class="literal">ordinateur</code>, il peut préparer et sauvegarder le plan pour
   cette commande et passer la valeur <code class="structfield">nom_hote</code> dans le paramètre.
   La règle devra être réécrite ainsi :

   </p></div>

```sql
CREATE RULE ordinateur_del AS ON DELETE TO ordinateur
    DO DELETE FROM logiciel WHERE nom_hote = OLD.nom_hote;
   
```

<div class="pgContent"><p>
  </p><p>
   Maintenant, nous apercevons différents types de suppressions. Dans le cas
   d'un :

   </p></div>

```sql
DELETE FROM ordinateur WHERE nom_hote = 'mypc.local.net';
   
```

<div class="pgContent"><p>

   la table <code class="literal">ordinateur</code> est parcourue par l'index (rapide), et la
   commande lancée par le trigger pourrait aussi utiliser un parcours
   d'index (aussi rapide). La commande supplémentaire provenant de la règle
   serait :

   </p></div>

```sql
DELETE FROM logiciel WHERE ordinateur.nom_hote = 'mypc.local.net'
                       AND logiciel.nom_hote = ordinateur.nom_hote;
   
```

<div class="pgContent"><p>

   Comme il y a une configuration appropriée des index, le planificateur
   créera un plan :

   </p><pre class="literallayout">Nestloop
    -&gt;  Index Scan using comp_hostidx on ordinateur
    -&gt;  Index Scan using soft_hostidx on logiciel
   </pre><p>

   Donc, il n'y aurait pas trop de différence de performance entre le
   trigger et l'implémentation de la règle.
  </p><p>
   Avec la prochaine suppression, nous voulons nous débarrasser des 2000
   ordinateurs où <code class="structfield">nom_hote</code> commence avec <code class="literal">old</code>. Il
   existe deux commandes possibles pour ce faire. Voici l'une d'elle :

   </p></div>

```sql
DELETE FROM ordinateur WHERE nom_hote >= 'old'
                       AND nom_hote <  'ole'
   
```

<div class="pgContent"><p>

   La commande ajoutée par la règle sera :

   </p></div>

```sql
DELETE FROM logiciel WHERE ordinateur.nom_hote >= 'old'
                       AND ordinateur.nom_hote < 'ole'
                       AND logiciel.nom_hote = ordinateur.nom_hote;
   
```

<div class="pgContent"><p>

   avec le plan :

   </p><pre class="literallayout">Hash Join
    -&gt;  Seq Scan on logiciel
    -&gt;  Hash
    -&gt;  Index Scan using comp_hostidx on ordinateur
   </pre><p>

   L'autre commande possible est :

   </p></div>

```sql
DELETE FROM ordinateur WHERE nom_hote ~ '^old';
   
```

<div class="pgContent"><p>

   ce qui finira dans le plan d'exécution suivant pour la commande ajoutée
   par la règle :

   </p><pre class="literallayout">Nestloop
    -&gt;  Index Scan using comp_hostidx on ordinateur
    -&gt;  Index Scan using soft_hostidx on logiciel
   </pre><p>

   Ceci monte que le planificateur ne réalise pas que la qualification pour
   <code class="structfield">nom_hote</code> dans <code class="literal">ordinateur</code> pourrait aussi être
   utilisée pour un parcours d'index sur <code class="literal">logiciel</code> quand il existe
   plusieurs expressions de qualifications combinées avec <code class="literal">and</code>, ce
   qui correspond à ce qu'il fait dans la version expression rationnelle de la
   commande. Le trigger sera appelé une fois pour chacun des 2000 anciens
   ordinateurs qui doivent être supprimées, et ceci résultera en un parcours
   d'index sur <code class="literal">ordinateur</code> et 2000 parcours d'index sur
   <code class="literal">logiciel</code>. L'implémentation de la règle le fera en deux commandes
   qui utilisent les index. Et cela dépend de la taille globale de la table
   <code class="literal">logiciel</code>, si la règle sera toujours aussi rapide dans la
   situation du parcours séquentiel. 2000 exécutions de commandes à partir du
   trigger sur le gestionnaire SPI prend un peu de temps, même si tous les
   blocs d'index seront rapidement dans le cache.
  </p><p>
   La dernière commande que nous regardons est :

   </p></div>

```sql
DELETE FROM ordinateur WHERE constructeur = 'bim';
   
```

<div class="pgContent"><p>

   De nouveau, ceci pourrait résulter en de nombreuses lignes à supprimer dans
   <code class="literal">ordinateur</code>. Donc, le trigger lancera de nouveau de nombreuses
   commandes via l'exécuteur. La commande générée par la règle sera :

   </p></div>

```sql
DELETE FROM logiciel WHERE ordinateur.constructeur = 'bim'
                       AND logiciel.nom_hote = ordinateur.nom_hote;
   
```

<div class="pgContent"><p>

   Le plan pour cette commande sera encore la boucle imbriquée sur les deux
   parcours d'index, en utilisant seulement un index différent sur
   <code class="literal">ordinateur</code> :

   </p><pre class="programlisting">Nestloop
  -&gt;  Index Scan using comp_manufidx on ordinateur
  -&gt;  Index Scan using soft_hostidx on logiciel
   </pre><p>

   Dans chacun de ces cas, les commandes supplémentaires provenant du
   système de règles seront plus ou moins indépendantes du nombre de lignes
   affectées en une commande.
  </p><p>
   Voici le résumé, les règles seront seulement significativement plus lentes
   que les triggers si leur actions résultent en des jointures larges et
   mal qualifiées, une situation où le planificateur échoue.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="rules-status.html" title="39.6. Règles et statut de commande"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 39.6. Règles et statut de commande</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="rules.html" title="Chapitre 39. Système de règles"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/rules-triggers.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="xplang.html" title="Chapitre 40. Langages de procédures">Chapitre 40. Langages de procédures <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/rules-triggers.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/rules.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
