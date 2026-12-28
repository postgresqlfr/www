---
title: "6.2. Actualiser les données"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="dml.html">Manipulation de données</a></span> » <span class="breadcrumb-node">Actualiser les données</span><div class="supported-versions">Supported Versions: <a href="../18/dml-update.html">18</a> / <a href="../17/dml-update.html">17</a> / <strong>16</strong> / <a href="../15/dml-update.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="dml-insert.html" title="6.1. Insérer des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 6.1. Insérer des données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="dml.html" title="Chapitre 6. Manipulation de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/dml-update.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="dml-delete.html" title="6.3. Supprimer des données">6.3. Supprimer des données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 6\.2\. Actualiser les données { id="DML-UPDATE" }

<div class="pgContent"><a id="id-1.5.5.4.2" class="indexterm"></a><a id="id-1.5.5.4.3" class="indexterm"></a><a id="id-1.5.5.4.4" class="indexterm"></a><a id="id-1.5.5.4.5" class="indexterm"></a><p>
   La modification de données présentes en base est
   appelée mise à jour ou actualisation
   (<span class="foreignphrase"><em class="foreignphrase">update</em></span> en anglais).
   Il est possible de mettre à jour une ligne spécifique, toutes
   les lignes ou un sous-ensemble de lignes de la table. Chaque colonne peut
   être actualisée séparément ;
   les autres colonnes ne sont alors pas modifiées.
  </p><p>
   Pour mettre à jour les lignes existantes, utilisez la commande <a class="xref" href="sql-update.html" title="UPDATE"><span class="refentrytitle">UPDATE</span></a>. Trois informations sont
   nécessaires :
   </p><div class="orderedlist"><ol class="orderedlist compact" type="1"><li class="listitem"><p>le nom de la table et de la colonne à mettre à jour ;</p></li><li class="listitem"><p>la nouvelle valeur de la colonne ;</p></li><li class="listitem"><p>les lignes à mettre à jour.</p></li></ol></div><p>
  </p><p>
   Comme cela a été vu dans le <a class="xref" href="ddl.html" title="Chapitre 5. Définition des données">Chapitre 5</a>, le SQL ne donne pas,
   par défaut, d'identifiant unique pour les lignes. Il n'est, de ce fait,
   pas toujours possible d'indiquer directement la ligne à mettre à jour.
   On précise plutôt les conditions qu'une ligne doit remplir pour
   être mise à jour. Si la table possède une clé primaire
   (qu'elle soit déclarée ou non), une ligne unique peut être choisie en
   précisant une condition sur la clé primaire. Les outils graphiques
   d'accès aux bases de données utilisent ce principe pour permettre
   les modifications de lignes individuelles.
  </p><p>
   La commande suivante, par exemple, modifie tous les produits dont le prix
   est 5 en le passant à 10.
   </p></div>

```sql
UPDATE produits SET prix = 10 WHERE prix = 5;
```

<div class="pgContent"><p>
    Cela peut mettre à jour zéro, une, ou plusieurs lignes.
    L'exécution d'une commande <code class="literal">UPDATE</code> qui ne met à jour
    aucune ligne ne représente pas une erreur.
  </p><p>
   Dans le détail de la commande, on trouve tout d'abord, le mot-clé
   <code class="literal">UPDATE</code> suivi du nom de la table.
   Le nom de la table peut toujours être préfixé par un nom de
   schéma ; dans le cas contraire, elle est recherchée dans le chemin.
   On trouve ensuite le mot-clé <code class="literal">SET</code> suivi du nom de la
   colonne, un signe égal et la nouvelle valeur de la colonne, qui peut être
   une constante ou une expression scalaire.
  </p><p>
   Par exemple, pour augmenter de 10% le prix de tous les
   produits, on peut exécuter :
</p></div>

```sql
UPDATE produits SET prix = prix * 1.10;
```

<div class="pgContent"><p>
  </p><p>
   L'expression donnant la nouvelle valeur peut
   faire référence aux valeurs courantes de la ligne.
  </p><p>
   Il n'a pas été indiqué ici de clause <code class="literal">WHERE</code>.
   Si elle est omise, toutes les lignes de la table sont
   modifiées. Si elle est présente, seules les lignes qui remplissent la
   condition <code class="literal">WHERE</code> sont mises à jour.
   Le signe égal dans la clause <code class="literal">SET</code>
   réalise une affectation, alors que celui de la clause
   <code class="literal">WHERE</code> permet une comparaison. Pour autant, cela ne crée pas
   d'ambiguïté. La condition <code class="literal">WHERE</code> n'est pas
   nécessairement un test d'égalité ; de nombreux autres opérateurs existent
   (voir le <a class="xref" href="functions.html" title="Chapitre 9. Fonctions et opérateurs">Chapitre 9</a>). Mais le résultat de l'expression est
   booléen.
  </p><p>
   Il est possible d'actualiser plusieurs colonnes en
   une seule commande <code class="command">UPDATE</code> par l'indication de plusieurs
   colonnes dans la clause <code class="literal">SET</code>.
  </p><p>
   Par exemple :
</p></div>

```sql
UPDATE ma_table SET a = 5, b = 3, c = 1 WHERE a > 0;
```

<div class="pgContent"><p>
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="dml-insert.html" title="6.1. Insérer des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 6.1. Insérer des données</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="dml.html" title="Chapitre 6. Manipulation de données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/dml-update.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="dml-delete.html" title="6.3. Supprimer des données">6.3. Supprimer des données <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/dml-update.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/dml.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
