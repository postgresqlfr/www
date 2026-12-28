---
title: "52.6. Exécuteur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="overview.html">Présentation des mécanismes internes de PostgreSQL</a></span> » <span class="breadcrumb-node">Exécuteur</span><div class="supported-versions">Supported Versions: <a href="../18/executor.html">18</a> / <a href="../17/executor.html">17</a> / <strong>16</strong> / <a href="../15/executor.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="planner-optimizer.html" title="52.5. Planificateur/Optimiseur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.5. Planificateur/Optimiseur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/executor.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalogs.html" title="Chapitre 53. Catalogues système">Chapitre 53. Catalogues système <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 52\.6\. Exécuteur { id="EXECUTOR" }

<div class="pgContent"><p>
   L'<em class="firstterm">exécuteur</em> prend le plan créé par le
   planificateur/optimiseur et l'exécute récursivement pour extraire
   l'ensemble requis de lignes. Il s'agit principalement d'un mécanisme de
   pipeline en demande-envoi. Chaque fois qu'un nœud du plan est appelé,
   il doit apporter une ligne supplémentaire ou indiquer qu'il a fini d'envoyer
   des lignes.
  </p><p>
   Pour donner un exemple concret, on peut supposer que le nœud
   supérieur est un nœud <code class="literal">MergeJoin</code>. Avant de pouvoir faire une
   fusion, deux lignes doivent être récupérées (une pour chaque sous-plan).
   L'exécuteur s'appelle donc récursivement pour exécuter les sous-plans (en
   commençant par le sous-plan attaché à l'<code class="literal">arbre gauche</code>).
   Le nouveau nœud supérieur (le nœud supérieur du sous-plan
   gauche) est, par exemple, un nœud <code class="literal">Sort</code> (NdT : Tri)
   et un appel récursif est une nouvelle fois nécessaire pour obtenir une ligne
   en entrée. Le nœud fils de <code class="literal">Sort</code> pourrait être un
   nœud <code class="literal">SeqScan</code>, représentant la lecture réelle d'une table.
   L'exécution de ce nœud impose à l'exécuteur de récupérer une ligne à
   partir de la table et de la retourner au nœud appelant. Le nœud
   <code class="literal">Sort</code> appelle de façon répétée son fils pour obtenir
   toutes les lignes à trier. Quand l'entrée est épuisée (indiqué par le
   nœud fils renvoyant un NULL au lieu d'une ligne), le code de
   <code class="literal">Sort</code> est enfin capable de renvoyer sa première ligne en
   sortie, c'est-à-dire le premier suivant l'ordre de tri. Il conserve les
   lignes restantes en mémoire de façon à les renvoyer dans le bon ordre en
   réponse à des demandes ultérieures.
  </p><p>
   Le nœud <code class="literal">MergeJoin</code> demande de la même façon la
   première ligne à partir du sous-plan droit. Ensuite, il compare les deux
   lignes pour savoir si elles peuvent être jointes ; si c'est le cas, il
   renvoie la ligne de jointure à son appelant. Au prochain appel, ou
   immédiatement, s'il ne peut pas joindre la paire actuelle d'entrées, il
   avance sur la prochaine ligne d'une des deux tables (suivant le résultat de
   la comparaison), et vérifie à nouveau la correspondance. Éventuellement,
   un des sous-plans est épuisé et le nœud <code class="literal">MergeJoin</code> renvoie
   NULL pour indiquer qu'il n'y a plus de lignes jointes à former.
  </p><p>
   Les requêtes complexes peuvent nécessiter un grand nombre de niveaux de
   nœuds pour les plans, mais l'approche générale est la même :
   chaque nœud est exécuté et renvoie sa prochaine ligne en sortie à
   chaque fois qu'il est appelé. Chaque nœud est responsable aussi de
   l'application de toute expression de sélection ou de projection qui lui
   a été confiée par le planificateur.
  </p><p>
   Le mécanisme de l'exécuteur est utilisé pour évaluer les cinq types de
   requêtes de base en SQL : <code class="command">SELECT</code>,
   <code class="command">INSERT</code>, <code class="command">UPDATE</code>,
   <code class="command">DELETE</code> et <code class="command">MERGE</code>. Pour <code class="command">SELECT</code>, le code de
   l'exécuteur de plus haut niveau a uniquement besoin d'envoyer chaque ligne
   retournée par l'arbre plan de la requête vers le client. <code class="command">INSERT
   ... SELECT</code>, <code class="command">UPDATE</code>,
   <code class="command">DELETE</code> et <code class="command">MERGE</code> sont en réalité des <code class="command">SELECT</code>
   sous un nœud de plan haut niveau appelé <code class="literal">ModifyTable</code>.
  </p><p>
   <code class="command">INSERT ... SELECT</code> remplit les lignes de
   <code class="literal">ModifyTable</code> pour insertion. Pour
   <code class="command">UPDATE</code>, l'optimiseur s'arrange pour que chaque ligne
   traitée inclut toutes les valeurs mises à jour des colonnes, plus le
   <em class="firstterm">TID</em> (<span class="foreignphrase"><em class="foreignphrase">tuple ID</em></span>, ou
   identifiant de ligne) de la ligne cible originale ; cette donnée est
   envoyée au nœud <code class="literal">ModifyTable</code>, qui utilise l'information
   pour créer un nouveau nœud mis à jour et pour marquer l'ancienne ligne
   comme supprimée. Pour <code class="command">DELETE</code>, la seule colonne qui est
   réellement renvoyée par le plan est le TID, et le nœud
   <code class="literal">ModifyTable</code> utilise simplement le TID pour visiter
   chaque ligne cible et la marquer supprimée.
   Pour <code class="command">MERGE</code>, l'optimiseur joint les relations source et
   cible, et inclut toutes les valeurs de colonne requises par chaque clause
   <code class="literal">WHEN</code>, plus le TID de la ligne cible ; cette donnée
   est fournie au nœud <code class="literal">ModifyTable</code> qui utilise
   l'information pour trouver la clause <code class="literal">WHEN</code> à exécuter, puis
   insère, met à jour ou supprime la ligne cible, suivant le besoin exprimé.
  </p><p>
   Une simple commande <code class="command">INSERT ... VALUES</code> crée un arbre de
   plan trivial consistant en un seul nœud <code class="literal">Result</code>, qui
   calcule seulement une ligne résultat, en l'envoyant à
   <code class="literal">ModifyTable</code> pour réaliser l'insertion.
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="planner-optimizer.html" title="52.5. Planificateur/Optimiseur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 52.5. Planificateur/Optimiseur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="overview.html" title="Chapitre 52. Présentation des mécanismes internes de PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/executor.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="catalogs.html" title="Chapitre 53. Catalogues système">Chapitre 53. Catalogues système <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/executor.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/arch-dev.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
