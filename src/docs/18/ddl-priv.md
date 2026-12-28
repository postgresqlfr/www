---
title: "5.8. Droits"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="ddl.html">Définition des données</a></span> » <span class="breadcrumb-node">Droits</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/ddl-priv.html">17</a> / <a href="../16/ddl-priv.html">16</a> / <a href="../15/ddl-priv.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ddl-alter.html" title="5.7. Modification des tables"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.7. Modification des tables</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/ddl-priv.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-rowsecurity.html" title="5.9. Politiques de sécurité niveau ligne">5.9. Politiques de sécurité niveau ligne <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 5\.8\. Droits { id="DDL-PRIV" }

<div class="pgContent"><a id="id-1.5.4.10.2" class="indexterm"></a><a id="id-1.5.4.10.3" class="indexterm"></a><a id="id-1.5.4.10.4" class="indexterm"></a><a id="id-1.5.4.10.5" class="indexterm"></a><a id="id-1.5.4.10.6" class="indexterm"></a><a id="id-1.5.4.10.7" class="indexterm"></a><a id="id-1.5.4.10.8" class="indexterm"></a><p>
   Quand un objet est créé, il se voit affecter un propriétaire. Le
   propriétaire est normalement le rôle qui a exécuté la requête de création.
   Pour la plupart des objets, l'état initial est que seul le propriétaire et
   les superutilisateurs peuvent faire quelque chose avec cet objet. Pour
   permettre aux autres rôles de l'utiliser, des
   <em class="firstterm">droits</em> doivent être donnés.
  </p><p>
   Il existe un certain nombre de droits différents :
   <code class="literal">SELECT</code>, <code class="literal">INSERT</code>,
   <code class="literal">UPDATE</code>, <code class="literal">DELETE</code>,
   <code class="literal">TRUNCATE</code>, <code class="literal">REFERENCES</code>,
   <code class="literal">TRIGGER</code>, <code class="literal">CREATE</code>,
   <code class="literal">CONNECT</code>, <code class="literal">TEMPORARY</code>,
   <code class="literal">EXECUTE</code>, <code class="literal">USAGE</code>,
   <code class="literal">SET</code>, <code class="literal">ALTER SYSTEM</code>
   et <code class="literal">MAINTAIN</code>.
   Les droits
   applicables à un objet particulier varient selon le type d'objet
   (table, fonction...). Plus de détails sur la signification de ces droits
   sont donnés ci-dessous. La section et les chapitres suivants présentent
   l'utilisation de ces droits.
  </p><p>
   Le droit de modifier ou détruire un objet est inhérent au propriétaire de
   l'objet et ne peut ni être donné ni être enlevé. Néanmoins, comme tous les
   droits, il peut être hérité pour les membres du rôle propriétaire ;
   voir <a class="xref" href="role-membership.html" title="21.3. Appartenance d'un rôle">Section 21.3</a>.)
  </p><p>
   Un objet peut se voir affecter un nouveau propriétaire avec la commande
   <code class="command">ALTER</code> correspondant à l'objet, par exemple

   </p></div>

```sql
ALTER TABLE nom_table OWNER TO nouveau_propriétaire;
```

<div class="pgContent"><p>

   Les superutilisateurs peuvent toujours le faire. Les rôles ordinaires ne
   peuvent le faire que s'ils sont le propriétaire actuel de l'objet (ou qu'ils
   héritent des droits du rôle propriétaire) et qu'ils sont capables d'exécuter
   <code class="literal">SET ROLE</code> vers le nouveau rôle propriétaire.
   Tous les droits d'un objet de son ancien propriétaire sont transférés au
   nouveau propriétaire avec la propriété.
  </p><p>
   La commande <a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle">GRANT</span></a> est utilisée pour accorder des
   droits. Par exemple, si <code class="literal">joe</code> est un rôle et
   <code class="literal">comptes</code> une table, le droit de modifier la table
   <code class="literal">comptes</code> peut être accordé à <code class="literal">joe</code>
   avec :

   </p></div>

```sql
GRANT UPDATE ON comptes TO joe;
```

<div class="pgContent"><p>

   Écrire <code class="literal">ALL</code> à la place d'un droit spécifique accorde tous
   les droits applicables à ce type d'objet.
  </p><p>
   Le nom de <span class="quote">« <span class="quote">rôle</span> »</span> spécial <code class="literal">PUBLIC</code> peut être
   utilisé pour donner un droit à tous les rôles du système. De plus, les
   rôles de type <span class="quote">« <span class="quote">group</span> »</span> peuvent être configurés pour aider à la
   gestion des droits quand il y a beaucoup d'utilisateurs dans une base
    --  pour les détails, voir <a class="xref" href="user-manag.html" title="Chapitre 21. Rôles de la base de données">Chapitre 21</a>.
  </p><p>
   Pour révoquer un droit précédemment donné, on utilise la commande nommée
   <a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a>, comme dans l'exemple ci-dessous :

   </p></div>

```sql
REVOKE ALL ON comptes FROM PUBLIC;
```

<div class="pgContent"><p>
  </p><p>
   Habituellement, seul le propriétaire de l'objet ou un superutilisateur
   peuvent accorder ou révoquer les droits sur un objet. Néanmoins, il est
   possible de donner un droit <span class="quote">« <span class="quote">avec possibilité de
   transmission</span> »</span>(<span class="foreignphrase"><em class="foreignphrase"><span class="quote">« <span class="quote">with grant
   option</span> »</span></em></span>), qui donne à celui qui le reçoit le droit
   de donner ce droit à d'autres. Si cette option est ensuite révoquée, alors
   tous ceux qui ont reçu ce droit par cet utilisateur(directement ou
   indirectement via la chaîne des dons) perdent ce droit. Pour les détails,
   voir les pages de références <a class="xref" href="sql-grant.html" title="GRANT"><span class="refentrytitle">GRANT</span></a> et <a class="xref" href="sql-revoke.html" title="REVOKE"><span class="refentrytitle">REVOKE</span></a>.
  </p><p>
   Le propriétaire d'un objet peut décider de révoquer ses propres droits
   standards. Par exemple, il peut rendre une table en lecture seule pour eux
   comme pour les autres. Mais les propriétaires sont toujours traités comme
   ayant le droit de donner des droits, pour qu'ils puissent toujours
   retrouver leur anciens droits.
  </p><p>
   Les droits disponibles sont :

   </p><div class="variablelist"><dl class="variablelist"><dt id="DDL-PRIV-SELECT"><span class="term"><code class="literal">SELECT</code></span> <a href="#DDL-PRIV-SELECT" class="id_link">#</a></dt><dd><p>
       Autorise <code class="command">SELECT</code> de n'importe quelle colonne, ou
       colonnes, désignée(s) d'une table, vue, vue matérialisée ou tout autre
       objet utilisable comme une table. Permet aussi l'utilisation de
       <code class="command">COPY TO</code>. Ce droit est aussi nécessaire pour
       référencer les valeurs actuelles d'une colonne dans
       <code class="command">UPDATE</code>, <code class="command">DELETE</code> ou <code class="command">MERGE</code>. Pour les
       séquences, ce droit permet aussi d'utiliser la fonction
       <code class="function">currval</code>. Pour les « Large Objects », ce
       droit permet de lire l'objet binaire.
      </p></dd><dt id="DDL-PRIV-INSERT"><span class="term"><code class="literal">INSERT</code></span> <a href="#DDL-PRIV-INSERT" class="id_link">#</a></dt><dd><p>
       Permet l'<code class="command">INSERT</code> d'une nouvelle ligne dans une table,
       vue, etc. Peut être accordé sur des colonnes spécifiques, auquel cas
       seules ces colonnes pourront être affectées dans l'ordre
       <code class="command">INSERT</code> (les autres commandes recevront alors les
       valeurs par défaut). Permet aussi d'utiliser <code class="command">COPY
       FROM</code>.
      </p></dd><dt id="DDL-PRIV-UPDATE"><span class="term"><code class="literal">UPDATE</code></span> <a href="#DDL-PRIV-UPDATE" class="id_link">#</a></dt><dd><p>
       Autorise l'<code class="command">UPDATE</code> de n'importe quelle colonne, ou
       colonnes, désignée(s) d'une table, vue, etc.(En pratique, toute
       commande <code class="command">UPDATE</code> non triviale requiert en plus le
       droit <code class="literal">SELECT</code> puisqu'il faut se référer aux colonnes
       de la table pour déterminer les lignes à mettre à jour et/ou calculer
       les nouvelles valeurs des colonnes.) <code class="literal">SELECT ... FOR
       UPDATE</code> et <code class="literal">SELECT ... FOR SHARE</code> requièrent
       aussi ce droit sur au moins une colonne, en plus du droit
       <code class="literal">SELECT</code>. Pour les séquences, ce droit autorise
       l'usage des fonctions <code class="function">nextval</code> et
       <code class="function">setval</code>. Pour les « Large Objects », ce
       droit permet d'écrire dans l'objet ou de le tronquer.
      </p></dd><dt id="DDL-PRIV-DELETE"><span class="term"><code class="literal">DELETE</code></span> <a href="#DDL-PRIV-DELETE" class="id_link">#</a></dt><dd><p>
       Permet le <code class="command">DELETE</code> d'une ligne dans une table, vue,
       etc. (En pratique, toute commande <code class="command">DELETE</code> non
       triviale nécessite aussi le droit <code class="literal">SELECT</code> puisqu'il
       faut lire les colonnes de la table pour déterminer les lignes à
       supprimer.)
      </p></dd><dt id="DDL-PRIV-TRUNCATE"><span class="term"><code class="literal">TRUNCATE</code></span> <a href="#DDL-PRIV-TRUNCATE" class="id_link">#</a></dt><dd><p>
       Permet <code class="command">TRUNCATE</code> sur une table.
      </p></dd><dt id="DDL-PRIV-REFERENCES"><span class="term"><code class="literal">REFERENCES</code></span> <a href="#DDL-PRIV-REFERENCES" class="id_link">#</a></dt><dd><p>
       Permet la création de clés étrangères référençant une table, ou des
       colonnes spécifiques d'une table. Il faut faire particulièrement
       attention à donner ce droit car un utilisateur qui crée une clé
       étrangère peut forcer l'appel d'une fonction arbitraire, comme une
       fonction de conversion, et de telles fonctions seront appelées avec les
       droits du propriétaire de la table.
      </p></dd><dt id="DDL-PRIV-TRIGGER"><span class="term"><code class="literal">TRIGGER</code></span> <a href="#DDL-PRIV-TRIGGER" class="id_link">#</a></dt><dd><p>
       Permet la création d'un trigger sur une table, vue, etc. Il faut faire
       particulièrement attention à donner ce droit car tout trigger ajouté
       à une table ou à une vue sera ajouté avec les droits des utilisateurs
       qui la modifient.
      </p></dd><dt id="DDL-PRIV-CREATE"><span class="term"><code class="literal">CREATE</code></span> <a href="#DDL-PRIV-CREATE" class="id_link">#</a></dt><dd><p>
       Pour les bases de données, autorise la création de nouveaux schémas et
       publications dans la base, et autorise l'installation d'extensions de
       confiance dans la base de données.
      </p><p>
       Pour les schémas, autorise la création de nouveaux objets dans le
       schéma. Pour renommer un objet existant, vous devez posséder l'objet
       <span class="emphasis"><em>et</em></span> posséder ce droit pour le schéma de l'objet.
      </p><p>
       Pour les tablespaces, permet de créer des tables, index et fichiers
       temporaires dans le tablespace, et de créer des bases de données ayant
       ce tablespace comme tablespace par défaut.
      </p><p>
       Notez que révoquer ce droit ne modifiera pas l'emplacement des objets.
      </p></dd><dt id="DDL-PRIV-CONNECT"><span class="term"><code class="literal">CONNECT</code></span> <a href="#DDL-PRIV-CONNECT" class="id_link">#</a></dt><dd><p>
       Permet au bénéficiaire de ce droit de se connecter à la base de
       données. Ce droit est vérifié au démarrage de la connexion(en plus de
       la vérification de toute restriction imposée par le fichier
       <code class="filename">pg_hba.conf</code>).
      </p></dd><dt id="DDL-PRIV-TEMPORARY"><span class="term"><code class="literal">TEMPORARY</code></span> <a href="#DDL-PRIV-TEMPORARY" class="id_link">#</a></dt><dd><p>
       Permet aux tables temporaires d'être créées dans la base de données.
      </p></dd><dt id="DDL-PRIV-EXECUTE"><span class="term"><code class="literal">EXECUTE</code></span> <a href="#DDL-PRIV-EXECUTE" class="id_link">#</a></dt><dd><p>
       Permet d'appeler une fonction ou procédure, y compris en utilisant des
       opérateurs implémentés par-dessus la fonction. C'est le seul type de
       droit applicable aux fonctions et procédures.
      </p></dd><dt id="DDL-PRIV-USAGE"><span class="term"><code class="literal">USAGE</code></span> <a href="#DDL-PRIV-USAGE" class="id_link">#</a></dt><dd><p>
       Pour les langages procéduraux, permet d'utiliser le langage pour la
       création de fonctions. C'est le seul type de droit applicable aux
       langages procéduraux.
      </p><p>
       Pour les schémas, permet l'accès aux objets contenus dans le schéma
       (à supposer que les droit d'accès requis par les objets soient aussi
       respectés). Cela autorise essentiellement le bénéficiaire à
       <span class="quote">« <span class="quote">rechercher</span> »</span> des objets dans le schéma. Sans ce droit, il
       reste possible de voir les noms des objets, par exemple en consultant
       les catalogues système. Après révocation de ce droit, les sessions
       existantes peuvent avoir des ordres ayant précédemment effectué cette
       recherche, donc ce n'est pas une manière totalement sûre d'interdire
       l'accès à un objet.
      </p><p>
       Pour les séquences, permet l'utilisation des fonctions
       <code class="function">currval</code> et <code class="function">nextval</code>.
      </p><p>
       Pour les types et domaines, permet l'utilisation du type ou domaine
       dans la création de tables, fonctions et autres objets. (Notez que ce
       droit ne contrôle pas l'<span class="quote">« <span class="quote">utilisation</span> »</span> de ce type, comme
       les valeurs apparaissant dans les requêtes. Il se limite à interdire
       la création d'objets qui dépendent de ce type. Le but principal de ce
       droit est de contrôler quels utilisateurs peuvent créer des
       dépendances envers un type, qui pourraient empêcher le propriétaire de
       modifier le type plus tard.)
      </p><p>
       Pour les foreign data wrappers, permet la création de nouveaux serveurs
       avec ce wrapper.
      </p><p>
       Pour les serveurs distants
       (<span class="foreignphrase"><em class="foreignphrase">foreign servers</em></span>), permet la création
       de tables distantes utilisant le serveur. Les bénéficiaires du droit
       peuvent créer, modifier, supprimer leurs propres correspondances
       d'utilisateurs (<span class="foreignphrase"><em class="foreignphrase">user mappings</em></span>)
       associées à ce serveur.
      </p></dd><dt id="DDL-PRIV-SET"><span class="term"><code class="literal">SET</code></span> <a href="#DDL-PRIV-SET" class="id_link">#</a></dt><dd><p>
       Permet la configuration d'un paramètre à une nouvelle valeur dans la
       session en cours. (Bien que ce droit puisse être donné pour tout
       paramètre, ce ne serait pas sensé sauf pour les paramètres qui
       nécessitent l'attribut <code class="literal">SUPERUSER</code> pour le configurer.)
      </p></dd><dt id="DDL-PRIV-ALTER-SYSTEM"><span class="term"><code class="literal">ALTER SYSTEM</code></span> <a href="#DDL-PRIV-ALTER-SYSTEM" class="id_link">#</a></dt><dd><p>
       Permet la configuration d'un paramètre du serveur avec une nouvelle
       valeur en utilisant la commande <a class="xref" href="sql-altersystem.html" title="ALTER SYSTEM"><span class="refentrytitle">ALTER SYSTEM</span></a>.
      </p></dd><dt id="DDL-PRIV-MAINTAIN"><span class="term"><code class="literal">MAINTAIN</code></span> <a href="#DDL-PRIV-MAINTAIN" class="id_link">#</a></dt><dd><p>
       Permet <code class="command">VACUUM</code>, <code class="command">ANALYZE</code>,
       <code class="command">CLUSTER</code>, <code class="command">REFRESH MATERIALIZED
       VIEW</code>, <code class="command">REINDEX</code>, <code class="command">LOCK
       TABLE</code> et les fonctions de manipulation des statistiques
       d'un objet de la base (voir <a class="xref" href="functions-admin.html#FUNCTIONS-ADMIN-STATSMOD" title="Tableau 9.105. Fonctions de manipulation des statistiques des objets de la base">Tableau 9.105</a>)
       sur une relation.
      </p></dd></dl></div><p>

   Les droits requis par d'autres commandes sont listés sur la page de
   référence de la commande.
  </p><p id="DDL-PRIV-DEFAULT">
   Par défaut, PostgreSQL accorde des droits sur certains types d'objets à
   <code class="literal">PUBLIC</code> dès la création des objets. Aucun droit n'est
   accordé à <code class="literal">PUBLIC</code> par défaut sur les tables, colonnes de
   table, séquences, foreign data wrappers, serveurs distants, large objects,
   schémas, tablespaces et paramètres de configuration. Pour les autres types
   d'objets, les droits par
   défaut accordés à <code class="literal">PUBLIC</code> sont les suivants : sur
   les bases de données : les droits <code class="literal">CONNECT</code> et
   <code class="literal">TEMPORARY</code>(création de table temporaire) ; sur les
   fonctions et procédures : le droit <code class="literal">EXECUTE</code>  ;
   et sur les langages et types de données (y compris les domaines) : le
   droit  <code class="literal">USAGE</code>. Bien sûr, le propriétaire de l'objet peut
   révoquer, à l'aide de la commande <code class="command">REVOKE</code>, les droits
   par défaut comme ceux expressément accordés. (Pour une sécurité maximale,
   ordonnez <code class="command">REVOKE</code> dans la même transaction que celle qui
   crée l'objet ; il n'y a alors aucune fenêtre où un autre utilisateur
   peut utiliser l'objet.) Ces droits par défaut peuvent aussi être remplacés
   avec la commande <a class="xref" href="sql-alterdefaultprivileges.html" title="ALTER DEFAULT PRIVILEGES"><span class="refentrytitle">ALTER DEFAULT PRIVILEGES</span></a>.
  </p><p>
   <a class="xref" href="ddl-priv.html#PRIVILEGE-ABBREVS-TABLE" title="Tableau 5.1. Abréviations des droits dans les ACL">Tableau 5.1</a> liste les abréviations à une
   lettre utilisées pour les types de droits dans les valeurs des
   <em class="firstterm"><acronym class="acronym">ACL</acronym></em> (listes de contrôle d'accès). Vous verrez ces
   lettres dans la sortie des commandes <a class="xref" href="app-psql.html" title="psql"><span class="refentrytitle"><span class="application">psql</span></span></a> plus bas,
   ou en consultant les colonnes <acronym class="acronym">ACL</acronym> des catalogues système.
  </p><div class="table" id="PRIVILEGE-ABBREVS-TABLE"><p class="title"><strong>Tableau 5.1. Abréviations des droits dans les <acronym class="acronym">ACL</acronym></strong></p><div class="table-contents"><table class="table" summary="Abréviations des droits dans les ACL" border="1"><colgroup><col class="col1" /><col class="col2" /><col class="col3" /></colgroup><thead><tr><th>Droit</th><th>Abréviation</th><th>Types d'objets concernés</th></tr></thead><tbody><tr><td><code class="literal">SELECT</code></td><td><code class="literal">r</code> (<span class="quote">« <span class="quote">read</span> »</span>)</td><td>
       <code class="literal">LARGE OBJECT</code>,
       <code class="literal">SEQUENCE</code>,
       <code class="literal">TABLE</code> (et objets similaires à des tables),
       colonne de table
      </td></tr><tr><td><code class="literal">INSERT</code></td><td><code class="literal">a</code> (<span class="quote">« <span class="quote">append</span> »</span>)</td><td><code class="literal">TABLE</code>, colonne de table</td></tr><tr><td><code class="literal">UPDATE</code></td><td><code class="literal">w</code> (<span class="quote">« <span class="quote">write</span> »</span>)</td><td>
       <code class="literal">LARGE OBJECT</code>,
       <code class="literal">SEQUENCE</code>,
       <code class="literal">TABLE</code>,
       colonne de table
      </td></tr><tr><td><code class="literal">DELETE</code></td><td><code class="literal">d</code></td><td><code class="literal">TABLE</code></td></tr><tr><td><code class="literal">TRUNCATE</code></td><td><code class="literal">D</code></td><td><code class="literal">TABLE</code></td></tr><tr><td><code class="literal">REFERENCES</code></td><td><code class="literal">x</code></td><td><code class="literal">TABLE</code>, colonne de table</td></tr><tr><td><code class="literal">TRIGGER</code></td><td><code class="literal">t</code></td><td><code class="literal">TABLE</code></td></tr><tr><td><code class="literal">CREATE</code></td><td><code class="literal">C</code></td><td>
       <code class="literal">DATABASE</code>,
       <code class="literal">SCHEMA</code>,
       <code class="literal">TABLESPACE</code>
      </td></tr><tr><td><code class="literal">CONNECT</code></td><td><code class="literal">c</code></td><td><code class="literal">DATABASE</code></td></tr><tr><td><code class="literal">TEMPORARY</code></td><td><code class="literal">T</code></td><td><code class="literal">DATABASE</code></td></tr><tr><td><code class="literal">EXECUTE</code></td><td><code class="literal">X</code></td><td><code class="literal">FUNCTION</code>, <code class="literal">PROCEDURE</code></td></tr><tr><td><code class="literal">USAGE</code></td><td><code class="literal">U</code></td><td>
       <code class="literal">DOMAIN</code>,
       <code class="literal">FOREIGN DATA WRAPPER</code>,
       <code class="literal">FOREIGN SERVER</code>,
       <code class="literal">LANGUAGE</code>,
       <code class="literal">SCHEMA</code>,
       <code class="literal">SEQUENCE</code>,
       <code class="literal">TYPE</code>
      </td></tr><tr><td><code class="literal">SET</code></td><td><code class="literal">s</code></td><td><code class="literal">PARAMETER</code></td></tr><tr><td><code class="literal">ALTER SYSTEM</code></td><td><code class="literal">A</code></td><td><code class="literal">PARAMETER</code></td></tr><tr><td><code class="literal">MAINTAIN</code></td><td><code class="literal">m</code></td><td><code class="literal">TABLE</code></td></tr></tbody></table></div></div><br class="table-break" /><p>
   <a class="xref" href="ddl-priv.html#PRIVILEGES-SUMMARY-TABLE" title="Tableau 5.2. Résumé des droits d'accès">Tableau 5.2</a> résume les droits disponibles
   pour chaque objet SQL, avec les abréviations ci-dessus. Il affiche aussi
   la commande <span class="application">psql</span> à utiliser pour consulter les
   valeurs des droits de chaque type d'objet.
  </p><div class="table" id="PRIVILEGES-SUMMARY-TABLE"><p class="title"><strong>Tableau 5.2. Résumé des droits d'accès</strong></p><div class="table-contents"><table class="table" summary="Résumé des droits d'accès" border="1"><colgroup><col class="col1" /><col class="col2" /><col class="col3" /><col class="col4" /></colgroup><thead><tr><th>Type d'objet</th><th>Tous les droits</th><th>Droits par défaut pour <code class="literal">PUBLIC</code></th><th>Commande <span class="application">psql</span></th></tr></thead><tbody><tr><td><code class="literal">DATABASE</code></td><td><code class="literal">CTc</code></td><td><code class="literal">Tc</code></td><td><code class="literal">\l</code></td></tr><tr><td><code class="literal">DOMAIN</code></td><td><code class="literal">U</code></td><td><code class="literal">U</code></td><td><code class="literal">\dD+</code></td></tr><tr><td><code class="literal">FUNCTION</code> ou <code class="literal">PROCEDURE</code></td><td><code class="literal">X</code></td><td><code class="literal">X</code></td><td><code class="literal">\df+</code></td></tr><tr><td><code class="literal">FOREIGN DATA WRAPPER</code></td><td><code class="literal">U</code></td><td>aucun</td><td><code class="literal">\dew+</code></td></tr><tr><td><code class="literal">FOREIGN SERVER</code></td><td><code class="literal">U</code></td><td>aucun</td><td><code class="literal">\des+</code></td></tr><tr><td><code class="literal">LANGUAGE</code></td><td><code class="literal">U</code></td><td><code class="literal">U</code></td><td><code class="literal">\dL+</code></td></tr><tr><td><code class="literal">LARGE OBJECT</code></td><td><code class="literal">rw</code></td><td>aucun</td><td>\dl+</td></tr><tr><td><code class="literal">PARAMETER</code></td><td><code class="literal">sA</code></td><td>aucun</td><td><code class="literal">\dconfig+</code></td></tr><tr><td><code class="literal">SCHEMA</code></td><td><code class="literal">UC</code></td><td>aucun</td><td><code class="literal">\dn+</code></td></tr><tr><td><code class="literal">SEQUENCE</code></td><td><code class="literal">rwU</code></td><td>aucun</td><td><code class="literal">\dp</code></td></tr><tr><td><code class="literal">TABLE</code> (et objets similaires)</td><td><code class="literal">arwdDxtm</code></td><td>aucun</td><td><code class="literal">\dp</code></td></tr><tr><td>Colonne de table</td><td><code class="literal">arwx</code></td><td>aucun</td><td><code class="literal">\dp</code></td></tr><tr><td><code class="literal">TABLESPACE</code></td><td><code class="literal">C</code></td><td>aucun</td><td><code class="literal">\db+</code></td></tr><tr><td><code class="literal">TYPE</code></td><td><code class="literal">U</code></td><td><code class="literal">U</code></td><td><code class="literal">\dT+</code></td></tr></tbody></table></div></div><br class="table-break" /><p>
   <a id="id-1.5.4.10.24.1" class="indexterm"></a>
   Les droits accordés à un objet particulier sont affichés comme une liste
   d'entrées <code class="type">aclitem</code>, chacune ayant le format :
</p><pre class="synopsis">
<em class="replaceable"><code>grantee</code></em><code class="literal">=</code><em class="replaceable"><code>privilege-abbreviation</code></em>[<span class="optional"><code class="literal">*</code></span>]...<code class="literal">/</code><em class="replaceable"><code>grantor</code></em>
</pre><p>
   Chaque <code class="type">aclitem</code> liste tous les droits d'un rôle qui ont été
   donnés par un rôle particulier. Les droits spécifiques sont représentés par
   des abréviations sur une lettre à partir de
   <a class="xref" href="ddl-priv.html#PRIVILEGE-ABBREVS-TABLE" title="Tableau 5.1. Abréviations des droits dans les ACL">Tableau 5.1</a>, avec un <code class="literal">*</code>
   ajouté si le droit a été donné avec l'option <code class="literal">grant</code>.
   Par exemple, <code class="literal">calvin=r*w/hobbes</code>
   indique que le rôle <code class="literal">calvin</code> a le droit
   <code class="literal">SELECT</code> (<code class="literal">r</code>) avec possibilité de
   transmission (<span class="foreignphrase"><em class="foreignphrase"><span class="quote">« <span class="quote">with grant
   option</span> »</span></em></span>) ainsi que le droit
   <code class="literal">UPDATE</code> (<code class="literal">w</code>), sans retransmission
   possible ; droits accordés tous les deux par le rôle
   <code class="literal">hobbes</code>. Si <code class="literal">calvin</code> a aussi des droits
   sur le même objet accordés par un autre utilisateur, ils apparaîtraient
   comme une entrée <code class="type">aclitem</code> séparée. Un champ vide dans un
   <code class="type">aclitem</code> indique <code class="literal">PUBLIC</code>.
  </p><p>
   Par exemple, supposons que l'utilisateur <code class="literal">miriam</code> crée une
   table <code class="literal">mytable</code> et fasse :

   </p></div>

```sql
GRANT SELECT ON mytable TO PUBLIC;
GRANT SELECT, UPDATE, INSERT ON mytable TO admin;
GRANT SELECT (col1), UPDATE (col1) ON mytable TO miriam_rw;
```

<div class="pgContent"><p>

   alors dans <span class="application">psql</span>, la commande
   <code class="literal">\dp</code> afficherait :

   </p><pre class="programlisting">=&gt; \dp mytable
                                   Access privileges
 Schema |  Name   | Type  |   Access privileges    |   Column privileges   | Policies
--------+---------+-------+------------------------+-----------------------+----------
 public | mytable | table | miriam=arwdDxtm/miriam+| col1:                +|
        |         |       | =r/miriam             +|   miriam_rw=rw/miriam |
        |         |       | admin=arw/miriam       |                       |
(1 row)</pre><p>
  </p><p>
   Si la colonne <span class="quote">« <span class="quote">Droits d'accès</span> »</span> est vide pour un objet donné,
   cela signifie que l'objet a les droits par défaut(c'est-à-dire que
   l'entrée des droits dans les catalogues systèmes est NULL). Les droits par
   défaut incluent toujours tous les droits pour le propriétaire, et peuvent
   inclure certains droits pour <code class="literal">PUBLIC</code> en fonction du type
   d'objet comme expliqué plus haut. La première commande
   <code class="command">GRANT</code> ou <code class="command">REVOKE</code> sur un objet va
   instancier les droits par défaut (en produisant, par exemple,
   <code class="literal">miriam=arwdDxt/miriam</code>) puis les modifier selon la
   requête. De manière similaire, des entrées ne sont affichées dans
   <span class="quote">« <span class="quote">Droits d'accès à la colonne</span> »</span> que pour les colonnes qui n'ont
   pas les droits par défaut.(Note : dans ce contexte, on entend par
   <span class="quote">« <span class="quote">droits par défaut</span> »</span> les droits par défaut intégrés à
   PostgreSQL pour le type d'objet. Un objet dont les droits auront été
   affectés par une commande <code class="command">ALTER DEFAULT PRIVILEGES</code>
   montrera toujours une entrée de droits explicite qui inclue les effets du
   <code class="command">ALTER</code>.)
  </p><p>
   Notez que les droits de transmission (<span class="foreignphrase"><em class="foreignphrase">grant
   option</em></span>) implicites ne sont pas indiqués dans l'affichage
   des droits d'accès. Un <code class="literal">*</code> n'apparaîtra que si la
   transmission a été explicitement accordée à quelqu'un.
  </p><p>
   La colonne <span class="quote">« <span class="quote">Access privileges</span> »</span> affiche <code class="literal">(none)</code>
   quand les droits de l'objet sont non nuls mais vides. Cela signifie qu'aucun
   droit n'a été donné, y compris au propriétaire de l'objet  --  une
   situation rare. (Le propriétaire a toujours l'option grant implicite dans
   ce cas, et peut donc se redonner des droits, mais il n'en a aucun pour
   l'instant.)
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ddl-alter.html" title="5.7. Modification des tables"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 5.7. Modification des tables</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ddl.html" title="Chapitre 5. Définition des données"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/ddl-priv.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ddl-rowsecurity.html" title="5.9. Politiques de sécurité niveau ligne">5.9. Politiques de sécurité niveau ligne <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/ddl-priv.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ddl.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
