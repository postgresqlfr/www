---
title: "57.3. Fonctions d'aide pour les wrapper de données distantes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="fdwhandler.html">Écrire un wrapper de données distantes</a></span> » <span class="breadcrumb-node">Fonctions d'aide pour les wrapper de données distantes</span><div class="supported-versions">Supported Versions: <a href="../18/fdw-helpers.html">18</a> / <strong>17</strong> / <a href="../16/fdw-helpers.html">16</a> / <a href="../15/fdw-helpers.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="fdw-callbacks.html" title="57.2. Routines callback des wrappers de données distantes">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="fdwhandler.html" title="Chapitre 57. Écrire un wrapper de données distantes">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="fdw-planning.html" title="57.4. Planification de la requête avec un wrapper de données distantes">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">57.2. Routines callback des wrappers de données distantes </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> 57.4. Planification de la requête avec un wrapper de données distantes</td></tr></table></div></div>

## 57\.3\. Fonctions d'aide pour les wrapper de données distantes { id="FDW-HELPERS" }

<div class="pgContent"><p>
   Plusieurs fonctions d'aide sont exportées à partir du cœur du serveur, pour
   que les auteurs de wrappers de données distantes puissent accéder facilement
   aux attributs des objets en relation avec les wrappers, comme par exemple les
   options d'un wrapper. Pour utiliser une de ces fonctions, vous avez besoin
   d'inclure le fichier en-tête <code class="filename">foreign/foreign.h</code> dans
   votre fichier source. Cet en-tête définit aussi les types de structures qui
   sont renvoyés par ces fonctions.
  </p><p>
   </p><pre class="programlisting">
ForeignDataWrapper *
GetForeignDataWrapperExtended(Oid fdwid, bits16 flags);
   </pre><p>

   Cette fonction renvoie un objet <code class="structname">ForeignDataWrapper</code>
   pour le FDW avec l'OID précisé.
   Un objet <code class="structname">ForeignDataWrapper</code> contient
   les propriétés du FDW (voir <code class="filename">foreign/foreign.h</code>
   pour les détails).
   <code class="structfield">flags</code> est un masque de bit OU indiquant
   des options supplémentaires. Il peut prendre la valeur
   <code class="literal">FDW_MISSING_OK</code>, auquel cas un <code class="literal">NULL</code>
   est retourné comme résultat à l'appelant au lieu d'une erreur d'objet
   indéfini.
  </p><p>
   </p><pre class="programlisting">
ForeignDataWrapper *
GetForeignDataWrapper(Oid fdwid);
   </pre><p>

   Cette fonction renvoie un objet <code class="structname">ForeignDataWrapper</code>
   pour le wrapper de données distantes de l'OID spécifié. Un objet
   <code class="structname">ForeignDataWrapper</code> contient les propriétés du
   wrapper (voir <code class="filename">foreign/foreign.h</code> pour les détails).
  </p><p>
   </p><pre class="programlisting">
ForeignServer *
GetForeignServerExtended(Oid serverid, bits16 flags);
   </pre><p>

   Cette fonction renvoie un objet <code class="structname">ForeignServer</code>
   pour le FDW avec l'OID précisé.
   Un objet <code class="structname">ForeignServer</code> contient
   les propriétés du FDW (voir <code class="filename">foreign/foreign.h</code>
   pour les détails).
   <code class="structfield">flags</code> est un masque de bit OU indiquant
   des options supplémentaires. Il peut prendre la valeur
   <code class="literal">FSV_MISSING_OK</code>, auquel cas un <code class="literal">NULL</code>
   est retourné comme résultat à l'appelant au lieu d'une erreur d'objet
   indéfini.
  </p><p>
   </p><pre class="programlisting">
ForeignServer *
GetForeignServer(Oid serverid);
   </pre><p>

   Cette fonction renvoie un objet <code class="structname">ForeignServer</code>
   pour le serveur distant de l'OID donné. Un objet
   <code class="structname">ForeignServer</code> contient les propriétés du serveur
   (voir <code class="filename">foreign/foreign.h</code> pour les détails).
  </p><p>
   </p><pre class="programlisting">
UserMapping *
GetUserMapping(Oid userid, Oid serverid);
   </pre><p>

   Cette fonction renvoie un objet <code class="structname">UserMapping</code> pour
   la correspondance utilisateur du rôle donné sur le serveur donné.
   (S'il n'existe pas de correspondance utilisateur, la fonction renvoie
   la correspondance pour <code class="literal">PUBLIC</code> ou une erreur si cette
   dernière n'existe pas non plus.) Un objet
   <code class="structname">UserMapping</code> contient les propriétés de la
   correspondance utilisateur (voir <code class="filename">foreign/foreign.h</code>
   pour les détails).
  </p><p>
   </p><pre class="programlisting">
ForeignTable *
GetForeignTable(Oid relid);
   </pre><p>

   Cette fonction renvoie un objet <code class="structname">ForeignTable</code> pour
   la table distante de l'OID donné. Un objet
   <code class="structname">ForeignTable</code> contient les propriétés de la table
   distante (voir <code class="filename">foreign/foreign.h</code> pour les détails).
  </p><p>
   </p><pre class="programlisting">
List *
GetForeignColumnOptions(Oid relid, AttrNumber attnum);
   </pre><p>

   Cette fonction renvoie les opérations du wrapper de données distantes par
   colonne pour l'OID de la table distante donnée et le numéro de l'attribut
   sous la forme d'une liste de <code class="structname">DefElem</code>. NIL est
   renvoyé sur la colonne n'a pas d'options.
  </p><p>
   Certains types d'objets ont des fonctions de recherche basées sur le nom
   en plus de celles basées sur l'OID :
  </p><p>
   </p><pre class="programlisting">
ForeignDataWrapper *
GetForeignDataWrapperByName(const char *name, bool missing_ok);
   </pre><p>

   Cette fonction renvoie un objet <code class="structname">ForeignDataWrapper</code>
   pour le wrapper de données distante du nom indiqué. Si le wrapper n'est pas
   trouvé, cette fonction renvoie NULL si missing_ok vaut true, et renvoie
   une erreur sinon.
  </p><p>
   </p><pre class="programlisting">
ForeignServer *
GetForeignServerByName(const char *name, bool missing_ok);
   </pre><p>

   Cette fonction renvoie un objet <code class="structname">ForeignServer</code> pour
   le serveur distant du nom donné. Si le serveur n'est pas trouvé, cette
   fonction renvoie NULL si missing_ok vaut true, et renvoie une erreur sinon.
  </p></div>
