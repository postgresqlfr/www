---
title: "Chapitre 62. Définition de l'interface des méthodes d'accès aux tables"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 18.6</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-node">Définition de l'interface des méthodes d'accès aux tables</span><div class="supported-versions">Supported Versions: <strong>18</strong> / <a href="../17/tableam.html">17</a> / <a href="../16/tableam.html">16</a> / <a href="../15/tableam.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="geqo-biblio.html" title="61.4. Lectures supplémentaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 61.4. Lectures supplémentaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="internals.html" title="Partie VII. Internes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/tableam.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexam.html" title="Chapitre 63. Définition de l&#x27;interface des méthodes d&#x27;accès aux index">Chapitre 63. Définition de l&#x27;interface des méthodes d&#x27;accès aux index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## Chapitre 62\. Définition de l'interface des méthodes d'accès aux tables { id="TABLEAM" }

<div class="pgContent"><a id="id-1.10.14.2" class="indexterm"></a><a id="id-1.10.14.3" class="indexterm"></a><p>
  Ce chapitre explique l'interface entre le système
  <span class="productname">PostgreSQL</span> et les <em class="firstterm">méthodes d'accès aux
   tables</em>, qui gèrent le stockage des tables. Le cœur du système
  connaît très peu de choses sur ces méthodes d'accès en dehors de ce qui est
  spécifié ici, donc il est possible de développer de nouvelles méthodes
  d'accès en écrivant un code supplémentaire.
 </p><p>
  Chaque méthode d'accès aux tables est décrite par une ligne dans le
  catalogue système <a class="link" href="catalog-pg-am.html" title="52.3. pg_am"><code class="structname">pg_am</code></a>.
  L'enregistrement dans <code class="structname">pg_am</code> précise un nom et une
  <em class="firstterm">fonction de gestion</em> pour la méthode d'accès à la
  table. Ces enregistrements peuvent être créés et supprimés en utilisant les
  commandes SQL <a class="xref" href="sql-create-access-method.html" title="CREATE ACCESS METHOD"><span class="refentrytitle">CREATE ACCESS METHOD</span></a> et <a class="xref" href="sql-drop-access-method.html" title="DROP ACCESS METHOD"><span class="refentrytitle">DROP ACCESS METHOD</span></a>.
 </p><p>
  Une fonction de gestion de la méthode d'accès aux tables doit être déclarée
  comme acceptant un seul argument de type <code class="type">internal</code> et doit
  renvoyer le pseudo-type <code class="type">table_am_handler</code>. L'argument est une
  valeur bateau qui sert simplement à empêcher l'appel de fonctions de gestion
  à partir de simples commandes SQL.
 </p><p>
  Voici un script SQL d'une extension créant un gestionnaire
  d'accès de table :
 </p></div>

```sql
CREATE OR REPLACE FUNCTION my_tableam_handler(internal)
  RETURNS table_am_handler AS 'my_extension', 'my_tableam_handler'
  LANGUAGE C STRICT;

CREATE ACCESS METHOD myam TYPE TABLE HANDLER my_tableam_handler;
```

<div class="pgContent"><p>
  Le résultat de la fonction doit être un pointeur vers une structure de type
  <code class="structname">TableAmRoutine</code>, qui contient tout ce que le cœur du
  moteur a besoin de savoir pour utiliser la méthode d'accès aux tables. La
  valeur de retour doit avoir une durée de vie valable pour toute la durée
  d'exécution du serveur, ce qui se fait habituellement en la définissant
  comme une variable de type <code class="literal">static const</code> de façon globale.
 </p><p>
  Voici un fichier source avec ce qui pourrait ressembler à un gestionnaire de
  la méthode d'accès aux tables :
 </p><pre class="programlisting">
#include "postgres.h"

#include "access/tableam.h"
#include "fmgr.h"

PG_MODULE_MAGIC;

static const TableAmRoutine my_tableam_methods = {
    .type = T_TableAmRoutine,

    /* Methods of TableAmRoutine omitted from example, add them here. */
};

PG_FUNCTION_INFO_V1(my_tableam_handler);

Datum
my_tableam_handler(PG_FUNCTION_ARGS)
{
    PG_RETURN_POINTER(&amp;my_tableam_methods);
}

</pre><p>
  La structure <code class="structname">TableAmRoutine</code>, aussi appelée
  <em class="firstterm">structure API</em> de la méthode d'accès, définit le
  comportement de la méthode d'accès en utilisant des callbacks. Ces callbacks
  sont des pointeurs vers des fonctions C et ne sont pas visibles ou
  appelables au niveau du langage SQL. Tous les callbacks et leurs
  comportements sont définis dans la structure
  <code class="structname">TableAmRoutine</code> (avec des commentaires dans la
  structure définissant les prérequis des callbacks). La plupart des callbacks
  ont des fonctions wrapper, documentées du point de vue de l'utilisateur
  (plutôt que de l'implémenter) de la méthode d'accès aux tables. Pour les
  détails, voir le fichier <a class="ulink" href="https://git.postgresql.org/gitweb/?p=postgresql.git;a=blob;f=src/include/access/tableam.h;hb=head" target="_top">
   <code class="filename">src/include/access/tableam.h</code></a>.
 </p><p>
  Pour implémenter une méthode d'accès, un implémenteur aura habituellement
  besoin d'implémenter un type de ligne spécifique à une <acronym class="acronym">AM</acronym>
  (voir <a class="ulink" href="https://git.postgresql.org/gitweb/?p=postgresql.git;a=blob;f=src/include/executor/tuptable.h;hb=head" target="_top">
   <code class="filename">src/include/executor/tuptable.h</code></a>), qui permet à
  du code en dehors de la méthode d'accès de détenir des références sur les
  lignes de l'AM, et d'accéder aux colonnes de la ligne.
 </p><p>
  Actuellement, la façon dont un AM enregistre les données est très peu
  contrainte. Par exemple, il est possible, mais non requis, d'utiliser le
  cache disque de PostgreSQL. Au cas où il est utilisé, il est censé
  utiliser la disposition standard d'une page de
  <span class="productname">PostgreSQL</span> comme décrit dans <a class="xref" href="storage-page-layout.html" title="66.6. Emplacement des pages de la base de données">Section 66.6</a>.
 </p><p>
  Une importante contrainte de l'API de méthode d'accès aux tables est
  qu'actuellement, si l'AM veut accepter les modifications et/ou les index, il
  est nécessaire que chaque ligne ait un identifiant de ligne
  (<acronym class="acronym">TID</acronym>) consistant en un numéro de bloc et un numéro
  d'enregistrement (voir aussi <a class="xref" href="storage-page-layout.html" title="66.6. Emplacement des pages de la base de données">Section 66.6</a>). Il
  n'est pas strictement nécessaire que les sous-parties des
  <acronym class="acronym">TIDs</acronym> aient cette même signification, avoir un
  <code class="literal">heap</code>, mais si le support de parcours de bitmap est
  souhaité (c'est optionnel), le numéro de bloc doit fournir une localisation.
 </p><p>
  Pour la sécurité des données, un AM doit utiliser les <a class="link" href="wal.html" title="Chapitre 28. Fiabilité et journaux de transaction"><acronym class="acronym">WAL</acronym></a> de PostgreSQL ou une
  implémentation personnalisée. Si les <acronym class="acronym">WAL</acronym> sont choisis, des
  <a class="link" href="generic-wal.html" title="64.1. Enregistrements génériques des journaux de transactions">enregistrements génériques des WAL</a> peuvent
  être utilisés. Vous pouvez aussi implémenter un nouveau type d'enregistrements
  <acronym class="acronym">WAL</acronym> (voir <a class="link" href="custom-rmgr.html" title="64.2. Gestionnaires de ressources WAL personnalisées">Gestionnaire
  personnalisé de ressources WAL</a>).
 </p><p>
  Pour implémenter le support transactionnel d'une façon qui permet à
  différentes méthodes d'accès aux tables d'être accédées dans une seule
  transaction, il est généralement nécessaire d'intégrer ce qui se trouve dans
  <code class="filename">src/backend/access/transam/xlog.c</code>.
 </p><p>
  Tout développeur d'une nouvelle <code class="literal">méthode d'accès aux
   tables</code> peut se référer à l'implémentation existante de
  <code class="literal">heap</code> dans
  <code class="filename">src/backend/access/heap/heapam_handler.c</code> pour les
  détails de son implémentation.
 </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="geqo-biblio.html" title="61.4. Lectures supplémentaires"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 61.4. Lectures supplémentaires</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 18.6"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="internals.html" title="Partie VII. Internes"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/18/tableam.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="indexam.html" title="Chapitre 63. Définition de l&#x27;interface des méthodes d&#x27;accès aux index">Chapitre 63. Définition de l&#x27;interface des méthodes d&#x27;accès aux index <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/18/tableam.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/tableam.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
