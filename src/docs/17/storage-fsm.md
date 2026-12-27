---
title: "65.3. Carte des espaces libres"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="storage.html">Stockage physique de la base de données</a></span> » <span class="breadcrumb-node">Carte des espaces libres</span><div class="supported-versions">Supported Versions: <a href="../18/storage-fsm.html">18</a> / <strong>17</strong> / <a href="../16/storage-fsm.html">16</a> / <a href="../15/storage-fsm.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="storage-toast.html" title="65.2. TOAST">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="storage.html" title="Chapitre 65. Stockage physique de la base de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="storage-vm.html" title="65.4. Carte de visibilité">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">65.2. TOAST </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 65.4. Carte de visibilité</td></tr></table></div></div>

## 65\.3\. Carte des espaces libres { id="STORAGE-FSM" }

<div class="pgContent"><a id="id-1.10.18.5.2" class="indexterm"></a><a id="id-1.10.18.5.3" class="indexterm"></a><p>
   Chaque table et index, en dehors des index hash, a une carte des espaces libres
   (appelée aussi <acronym class="acronym">FSM</acronym>, acronyme de <span class="foreignphrase"><em class="foreignphrase">Free Space
    Map</em></span>) pour conserver la trace des emplacements disponibles dans
   la relation. Elle est stockée dans un fichier séparé du fichier des données. Le
   nom de fichier est le numéro relfilenode suivi du suffixe
   <code class="literal">_fsm</code>. Par exemple, si le relfilenode d'une relation est
   12345, la <acronym class="acronym">FSM</acronym> est stockée dans un fichier appelé
   <code class="filename">12345_fsm</code>, dans le même répertoire que celui utilisé pour le
   fichier des données.
  </p><p>
   La carte des espaces libres est organisée comme un arbre de pages
   <acronym class="acronym">FSM</acronym>. Les pages <acronym class="acronym">FSM</acronym> de niveau bas stockent
   l'espace libre disponible dans chaque page de la relation. Les niveaux
   supérieurs agrégent l'information des niveaux bas.
  </p><p>
   À l'intérieur de chaque page <acronym class="acronym">FSM</acronym> se trouve un arbre binaire
   stocké dans un tableau avec un octet par nœud. Chaque nœud final
   représente une page de la relation, ou une page FSM de niveau bas. Dans chaque
   nœud non final, la valeur la plus haute des valeurs enfants est stockée.
   Du coup, la valeur maximum de tous les nœuds se trouve à la racine.
  </p><p>
   Voir <code class="filename">src/backend/storage/freespace/README</code> pour plus de
   détails sur la façon dont la <acronym class="acronym">FSM</acronym> est structurée, et comment
   elle est mise à jour et recherchée. Le module <a class="xref" href="pgfreespacemap.html" title="F.27. pg_freespacemap -- examiner la carte des espaces libres">pg_freespacemap</a>
   peut être utilisé pour examiner l'information stockée dans les cartes d'espace
   libre.
  </p></div>
