---
title: "70.4. Implantation"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="gin.html">Index GIN</a></span> » <span class="breadcrumb-node">Implantation</span><div class="supported-versions">Supported Versions: <a href="../16/gin-implementation.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="gin-extensibility.html" title="70.3. Extensibilité"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 70.3. Extensibilité</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="gin.html" title="Chapitre 70. Index GIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/gin-implementation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gin-tips.html" title="70.5. Conseils et astuces sur GIN">70.5. Conseils et astuces sur GIN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 70\.4\. Implantation { id="GIN-IMPLEMENTATION" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="gin-implementation.html#GIN-FAST-UPDATE">70.4.1. Technique GIN de mise à jour rapide</a></span></dt><dt><span class="sect2"><a href="gin-implementation.html#GIN-PARTIAL-MATCH">70.4.2. Algorithme de mise en correspondance partielle</a></span></dt></dl></div><p>
   En interne, un index <acronym class="acronym">GIN</acronym> contient un index B-tree
   construit sur des clés, où chaque clé est une partie d'un ou plusieurs
   éléments indexé (un membre d'un tableau, par exemple) et où chaque
   enregistrement d'une page feuille contient soit un pointeur vers un B-tree
   de pointeurs vers la table (un <span class="quote">« <span class="quote">posting tree</span> »</span>), ou une liste
   simple de pointeurs vers les enregistrements (une <span class="quote">« <span class="quote">posting
   list</span> »</span>) quand la liste est suffisamment courte pour tenir dans un
   seul enregistrement d'index avec la valeur de la clé. <a class="xref" href="gin-implementation.html#GIN-INTERNALS-FIGURE" title="Figure 70.1. Cœur de GIN">Figure 70.1</a> illustre ces composants d'un index GIN.
  </p><p>
   À partir de <span class="productname">PostgreSQL</span> 9.1, des valeurs NULL de
   clé peuvent être incluses dans l'index. Par ailleurs, des NULLs fictifs
   sont inclus dans l'index pour des éléments indexés qui sont NULL ou ne
   contiennent aucune clé d'après <code class="function">extractValue</code>. Cela
   permet des recherches retournant des éléments vides.
  </p><p>
   Les index multi-colonnes <acronym class="acronym">GIN</acronym> sont implantés en
   construisant un seul B-tree sur des valeurs composites (numéro de colonne,
   valeur de clé). Les valeurs de clés pour les différentes colonnes peuvent
   être de types différents.
  </p><div class="figure" id="GIN-INTERNALS-FIGURE"><p class="title"><strong>Figure 70.1. Cœur de GIN</strong></p><div class="figure-contents"><div class="mediaobject"><object type="image/svg+xml" data="gin.svg" width="100%"></object></div></div></div><br class="figure-break" /></div>

### 70\.4\.1\. Technique GIN de mise à jour rapide { id="GIN-FAST-UPDATE" }

<div class="pgContent"><p>
    Mettre à jour un index <acronym class="acronym">GIN</acronym> a tendance à être lent en
    raison de la nature intrinsèque des index inversés : insérer ou
    mettre à jour un ligne de la table peut causer de nombreuses insertions
    dans l'index(une pour chaque clé extraite de l'élément indexé).
    <acronym class="acronym">GIN</acronym> est capable de reporter à plus tard la plupart de
    ce travail en insérant les nouveaux enregistrements dans une liste
    temporaire et non triée des entrées en attente. Quand un vacuum ou
    autoanalyze est déclenché sur la table, ou quand la fonction
    <code class="function">gin_clean_pending_list</code> est appelée, ou si la liste
    en attente devient plus importante que <a class="xref" href="runtime-config-client.html#GUC-GIN-PENDING-LIST-LIMIT">gin_pending_list_limit</a>, les entrées sont déplacées vers
    la structure de données <acronym class="acronym">GIN</acronym> principale en utilisant la
    même technique d'insertion de masse que durant la création de l'index.
    Ceci améliore grandement la vitesse de mise à jour de l'index
    <acronym class="acronym">GIN</acronym>, même en prenant en compte le surcoût engendré au
    niveau du vacuum. De plus, ce travail supplémentaire peut être attribué à
    un processus d'arrière-plan plutôt qu'à la requête en avant-plan.
   </p><p>
    Le principal défaut de cette approche est que les recherches doivent
    parcourir la liste d'entrées en attente en plus de l'index habituel, et
    que, par conséquent, une grande liste d'entrées en attente ralentira les
    recherches de manière significative. Un autre défaut est que, bien que la
    majorité des mises à jour sont rapides, une mise à jour qui rend la liste
    d'attente <span class="quote">« <span class="quote">trop grande</span> »</span> déclenchera un cycle de nettoyage
    immédiat et sera donc bien plus lente que les autres mises à jour. Une
    utilisation appropriée d'autovacuum peut minimiser ces deux problèmes.
   </p><p>
    Si la cohérence des temps de réponse est plus importante que la vitesse de
    mise à jour, l'utilisation de liste d'entrées en attente peut être
    désactivée en désactivant le paramètre de stockage
    <code class="literal">fastupdate</code> pour un index GIN. Voir <a class="xref" href="sql-createindex.html" title="CREATE INDEX"><span class="refentrytitle">CREATE INDEX</span></a> pour plus de détails.
   </p></div>

### 70\.4\.2\. Algorithme de mise en correspondance partielle { id="GIN-PARTIAL-MATCH" }

<div class="pgContent"><p>
    GIN peut accepter des requêtes de <span class="quote">« <span class="quote">correspondances
    partielles</span> »</span>, dans lesquelles la requête ne détermine pas une
    correspondance parfaite pour une ou plusieurs clés, mais que la
    correspondance tombe à une distance suffisamment proche des valeurs de
    clé (dans l'ordre de tri des clés déterminé par la méthode d'appui
    <code class="function">compare</code>). Au lieu de retourner une valeur de clé à
    mettre en correspondance de façon exacte, la méthode
    <code class="function">extractQuery</code> retourne une valeur de clé qui est la
    limite inférieure de la plage à rechercher, et retourne l'indicateur
    <code class="literal">pmatch</code> positionné à true. La plage de clé est alors
    parcourue en utilisant la méthode <code class="function">comparePartial</code>.
    <code class="function">comparePartial</code> doit renvoyer 0 pour une clé d'index
    correspondante, une valeur négative pour une non-correspondance qui est
    toujours dans la plage de recherche, et une valeur positive si la clé
    d'index est en dehors de la plage de correspondance.
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="gin-extensibility.html" title="70.3. Extensibilité"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 70.3. Extensibilité</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="gin.html" title="Chapitre 70. Index GIN"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/gin-implementation.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="gin-tips.html" title="70.5. Conseils et astuces sur GIN">70.5. Conseils et astuces sur GIN <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/gin-implementation.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/gin.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
