---
title: "57.3. Fonctions d'aide pour les wrapper de données distantes"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="fdwhandler.html">Écrire un wrapper de données distantes</a></span> » <span class="breadcrumb-node">Fonctions d'aide pour les wrapper de données distantes</span><div class="supported-versions">Supported Versions: <a href="../18/fdw-helpers.html">18</a> / <strong>17</strong> / <a href="../16/fdw-helpers.html">16</a> / <a href="../15/fdw-helpers.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="fdw-callbacks.html" title="57.2. Routines callback des wrappers de données distantes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 57.2. Routines callback des wrappers de données distantes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="fdwhandler.html" title="Chapitre 57. Écrire un wrapper de données distantes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/fdw-helpers.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="fdw-planning.html" title="57.4. Planification de la requête avec un wrapper de données distantes">57.4. Planification de la requête avec un wrapper de données distantes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="fdw-callbacks.html" title="57.2. Routines callback des wrappers de données distantes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 57.2. Routines callback des wrappers de données distantes</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 17.11"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="fdwhandler.html" title="Chapitre 57. Écrire un wrapper de données distantes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/17/fdw-helpers.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="fdw-planning.html" title="57.4. Planification de la requête avec un wrapper de données distantes">57.4. Planification de la requête avec un wrapper de données distantes <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/17/fdw-helpers.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/fdwhandler.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
