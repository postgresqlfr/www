---
title: "29.1. Publication"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="admin.html">Administration du serveur</a></span> » <span class="breadcrumb-link"><a href="logical-replication.html">Réplication logique</a></span> » <span class="breadcrumb-node">Publication</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/logical-replication-publication.html">17</a> / <a href="../16/logical-replication-publication.html">16</a> / <a href="../15/logical-replication-publication.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 29. Réplication logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-publication.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-subscription.html" title="29.2. Abonnement">29.2. Abonnement <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 29\.1\. Publication { id="LOGICAL-REPLICATION-PUBLICATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="logical-replication-publication.html#LOGICAL-REPLICATION-PUBLICATION-REPLICA-IDENTITY">29.1.1. Identité de réplicat</a></span></dt></dl></div><p>
   Une <em class="firstterm">publication</em> peut être définie sur n'importe quel
   serveur primaire de réplication physique. Le nœud sur laquelle la
   publication est définie est nommé <em class="firstterm">publieur</em>. Une
   publication est un ensemble de modifications générées par une table ou un
   groupe de tables et peut aussi être défini comme un ensemble de modifications
   ou un ensemble de réplication. Chaque publication existe au sein d'une seule
   base de données.
  </p><p>
   Les publications sont différenciées du schéma et n'ont pas d'impact sur la
   manière dont la base est accédée. Chaque table peut être ajoutée à
   différentes publications au besoin. Actuellement, les publications ne
   contiennent que les tables et toutes les tables d'un schéma. Les objets
   doivent être ajoutés explicitement, sauf si la publication a été créée pour
   toutes les tables (<code class="literal">ALL TABLES</code>).
  </p><p>
   Les publications peuvent choisir de limiter les changements qu'elles
   produisent avec n'importe quelle combinaison de <code class="command">INSERT</code>,
   <code class="command">UPDATE</code>, <code class="command">DELETE</code> et
   <code class="command">TRUNCATE</code>, ceci d'une façon similaire à l'activation de
   triggers en fonction d'un certain type d'événement. Par défaut, tous les
   types d'opération sont répliqués. Ces spécifications de publication
   s'appliquent seulement pour les opérations DML ; elles n'affectent pas
   la copie initiale de synchronisation des données. (Les filtres de ligne
   n'ont pas d'effet pour la commande <code class="command">TRUNCATE</code>. Voir <a class="xref" href="logical-replication-row-filter.html" title="29.4. Filtres de lignes">Section 29.4</a>.)
  </p><p>
   Chaque publication peut avoir plusieurs abonnés.
  </p><p>
   Une publication est créée en utilisant la commande <a class="link" href="sql-createpublication.html" title="CREATE PUBLICATION"><code class="command">CREATE PUBLICATION</code></a>
   et peut ensuite être modifiée ou supprimée en utilisant la commande
   correspondante.
  </p><p>
   Les tables individuelles peuvent être ajoutées ou supprimées dynamiquement en
   utilisant <a class="link" href="sql-alterpublication.html" title="ALTER PUBLICATION"><code class="command">ALTER
   PUBLICATION</code></a>. Les opérations <code class="literal">ADD TABLE</code> et
   <code class="literal">DROP TABLE</code> sont toutes les deux transactionnelles ;
   de ce fait, une table va commencer ou arrêter de répliquer dans le bon
   instantané seulement une fois que la transaction a été validée.
  </p></div>

### 29\.1\.1\. Identité de réplicat { id="LOGICAL-REPLICATION-PUBLICATION-REPLICA-IDENTITY" }

<div class="pgContent"><p>
    Une table publiée doit avoir une <em class="firstterm">identité de réplicat</em>
    configurée pour être capable de répliquer les opérations
    <code class="command">UPDATE</code> et <code class="command">DELETE</code>, pour que les lignes
    ciblées par les mises à jour ou suppressions puissent être identifiées sur
    l'abonné.
   </p><p>
    Par défaut, il s'agit de la clé primaire, s'il en existe une. Une contrainte
    d'unicité (avec quelques prérequis supplémentaires) peut aussi être
    configurée comme une identité de réplicat. Si la table n'a pas de contrainte
    convenable, alors son identité de réplicat peut être configurée à
    <code class="literal">FULL</code>, ce qui signifie que la ligne entière devient la
    clé. Quand l'identité de réplicat <code class="literal">FULL</code> est indiquée,
    les index peuvent être utilisés sur le côté abonné pour rechercher les
    lignes. Les index candidats doivent être des btree ou des hash, non
    partiels, et le champ le plus à gauche doit être une colonne (pas une
    expression) qui référence la colonne de la table publiée. Ces restrictions
    sur les propriétés de l'index (sans unicité) adhèrent à certaines des
    restrictions posées sur les clés primaires. Si aucun index ne convient,
    la recherche sur l'abonné peut être très inefficace, donc l'identité de
    réplicat <code class="literal">FULL</code> doit seulement être utilisée si aucune
    autre solution n'est possible.
   </p><p>
    Si une identité de réplicat autre que <code class="literal">FULL</code> est configuré
    sur le côté publieur, une identité de réplicat comprenant les mêmes colonnes
    ou moins de colonnes doit être configuré sur le côté abonné.
   </p><p>
    Les tables avec une identité de réplicat définie comme
    <code class="literal">NOTHING</code>, <code class="literal">DEFAULT</code> sans une clé
    primaire, ou <code class="literal">USING INDEX</code> avec une clé supprimée, ne
    peuvent pas prendre en compte des opérations <code class="command">UPDATE</code> ou
    <code class="command">DELETE</code> lorsqu'elles sont inclus dans une publication
    répliquant ces actions. Tenter de telles opérations résultera en une erreur
    sur le publieur.
   </p><p>
    Les opérations <code class="command">INSERT</code> peuvent s'exécuter quelque soit
    l'identité de réplicat.
   </p><p>
    Voir <a class="link" href="sql-altertable.html#SQL-ALTERTABLE-REPLICA-IDENTITY"><code class="literal">ALTER
    TABLE...REPLICA IDENTITY</code></a> pour des détails sur la
    configuration de l'identité de réplicat.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> Chapitre 29. Réplication logique</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="logical-replication.html" title="Chapitre 29. Réplication logique"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/logical-replication-publication.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="logical-replication-subscription.html" title="29.2. Abonnement">29.2. Abonnement <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/logical-replication-publication.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/logical-replication.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
