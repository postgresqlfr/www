---
title: "CREATE SCHEMA"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE SCHEMA</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createschema.html">18</a> / <a href="../17/sql-createschema.html">17</a> / <strong>16</strong> / <a href="../15/sql-createschema.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createrule.html" title="CREATE RULE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE RULE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-createschema.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createsequence.html" title="CREATE SEQUENCE">CREATE SEQUENCE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATESCHEMA"></a><div class="titlepage"></div><a id="id-1.9.3.80.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE SCHEMA</span>

<div class="pgContent"><p>CREATE SCHEMA — Définir un nouveau schéma</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE SCHEMA <em class="replaceable"><code>nom_schéma</code></em> [ AUTHORIZATION <em class="replaceable"><code>spécification_rôle</code></em> ] [ <em class="replaceable"><code>élément_schéma</code></em> [ ... ] ]
CREATE SCHEMA AUTHORIZATION <em class="replaceable"><code>spécification_rôle</code></em> [ <em class="replaceable"><code>élément_schéma</code></em> [ ... ] ]
CREATE SCHEMA IF NOT EXISTS <em class="replaceable"><code>nom_schéma</code></em> [ AUTHORIZATION <em class="replaceable"><code>spécification_rôle</code></em> ]
CREATE SCHEMA IF NOT EXISTS AUTHORIZATION <em class="replaceable"><code>spécification_rôle</code></em>

<span class="phrase">où <em class="replaceable"><code>spécification_rôle</code></em> peut valoir :</span>

    <em class="replaceable"><code>user_name</code></em>
  | CURRENT_ROLE
  | CURRENT_USER
  | SESSION_USER</pre></div>

## Description { id="id-1.9.3.80.5" }

<div class="pgContent"><p>
   <code class="command">CREATE SCHEMA</code> crée un nouveau schéma dans la base de
   données. Le nom du schéma doit être unique au sein de la base de données.
  </p><p>
   Un schéma est essentiellement un espace de noms : il contient des
   objets nommés (tables, types de données, fonctions et opérateurs) dont les
   noms peuvent être identiques à ceux d'objets d'autres schémas.
   Les objets nommés sont accessibles en préfixant leur nom de celui du
   schéma (on dit alors que le nom est <span class="quote">« <span class="quote">qualifié</span> »</span> du nom du schéma),
   ou par la configuration d'un chemin de recherche incluant
   le(s) schéma(s) désiré(s). Une commande <code class="command">CREATE</code>
   qui spécifie un objet non qualifié crée l'objet dans le schéma courant
   (le premier dans le chemin de recherche, obtenu par
   la fonction <code class="function">current_schema</code>).
  </p><p>
   <code class="command">CREATE SCHEMA</code> peut éventuellement inclure des
   sous-commandes de création d'objets dans le nouveau schéma.
   Les sous-commandes sont traitées à la façon de commandes
   séparées lancées après la création du schéma. La différence réside dans l'utilisation
   de la clause <code class="literal">AUTHORIZATION</code>. Dans ce cas, l'utilisateur est
   propriétaire de tous les objets créés.
  </p></div>

## Paramètres { id="id-1.9.3.80.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><em class="replaceable"><code>nom_schéma</code></em></span></dt><dd><p>
      Le nom du schéma à créer. S'il est oublié, le paramètre <em class="replaceable"><code>nomutilisateur</code></em> est utilisé comme nom
      de schéma. Le nom ne peut pas débuter par <code class="literal">pg_</code>, ces
      noms étant réservés aux schémas du système.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_utilisateur</code></em></span></dt><dd><p>
      Le nom de l'utilisateur à qui appartient le schéma. Par défaut, il
      s'agit de l'utilisateur qui exécute la commande. Pour créer un schéma
      dont le propriétaire est un autre rôle, vous devez être capable d'utiliser
      <code class="literal">SET ROLE</code> vers ce rôle.
     </p></dd><dt><span class="term"><em class="replaceable"><code>élément_schéma</code></em></span></dt><dd><p>
      Une instruction SQL qui définit un objet à créer dans le schéma.
      À ce jour, seules <code class="command">CREATE TABLE</code>,
      <code class="command">CREATE VIEW</code>, <code class="command">CREATE SEQUENCE</code>,
      <code class="command">CREATE TRIGGER</code> et <code class="command">GRANT</code>
      peuvent être utilisées dans la commande <code class="command">CREATE SCHEMA</code>.
      Les autres types d'objets sont créés dans des commandes séparées
      après la création du schéma.
     </p></dd><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne rien faire (en dehors de l'envoi d'un message d'avertissement) si un
      schéma de même nom existe déjà. Les sous-commandes <em class="replaceable"><code>élément_schéma</code></em> ne peuvent pas être
      utilisées quand cette option est indiquée.
     </p></dd></dl></div></div>

## Notes { id="id-1.9.3.80.7" }

<div class="pgContent"><p>
   Pour créer un schéma, l'utilisateur doit avoir le droit
   <code class="literal">CREATE</code> sur la base de données. (Les
   superutilisateurs contournent cette vérification.)
  </p></div>

## Exemples { id="id-1.9.3.80.8" }

<div class="pgContent"><p>
   Créer un schéma :
   </p></div>

```sql
CREATE SCHEMA mon_schema;
  
```

<div class="pgContent"><p>
 </p><p>
  Créer un schéma pour l'utilisateur <code class="literal">joe</code>, schéma
  nommé <code class="literal">joe</code> :
  </p></div>

```sql
CREATE SCHEMA AUTHORIZATION joe;
  
```

<div class="pgContent"><p>
 </p><p>
  Créer un schéma nommé <code class="literal">test</code> dont le propriétaire sera
  l'utilisateur <code class="literal">joe</code>, sauf s'il existe déjà un schéma
  <code class="literal">test</code> (peu importe si <code class="literal">joe</code> est le
  propriétaire du schéma existant).
  </p></div>

```sql
CREATE SCHEMA IF NOT EXISTS test AUTHORIZATION joe;
  
```

<div class="pgContent"><p>
 </p><p>
  Créer un schéma et lui ajouter une table et une vue :
  </p></div>

```sql
CREATE SCHEMA hollywood
    CREATE TABLE films (titre text, sortie date, recompenses text[])
    CREATE VIEW gagnants AS
        SELECT titre, sortie FROM films WHERE recompenses IS NOT NULL;
  
```

<div class="pgContent"><p>
  Les sous-commandes ne sont pas terminées par un point-virgule.
 </p><p>
  La même chose, autre écriture :
  </p></div>

```sql
CREATE SCHEMA hollywood;
CREATE TABLE hollywood.films (titre text, sortie date, recompenses text[]);
CREATE VIEW hollywood.gagnants AS
    SELECT titre, sortie FROM hollywood.films WHERE recompenses IS NOT NULL;
  
```

<div class="pgContent"><p>
 </p></div>

## Compatibilité { id="id-1.9.3.80.9" }

<div class="pgContent"><p>
  Le standard SQL autorise une clause <code class="literal">DEFAULT CHARACTER SET</code> dans
  <code class="command">CREATE SCHEMA</code>, et des types de sous-commandes
  en plus grand nombre que ceux supportés actuellement par <span class="productname">PostgreSQL</span>.
 </p><p>
  Le standard SQL n'impose pas d'ordre d'apparition des sous-commandes dans
  <code class="command">CREATE SCHEMA</code>.
  L'implantation actuelle de <span class="productname">PostgreSQL</span> ne gère
  pas tous les cas de références futures dans les sous-commandes. Il peut
  s'avérer nécessaire de réordonner les sous-commandes pour éviter ces
  références.
 </p><p>
  Dans le standard SQL, le propriétaire d'un schéma est également propriétaire
  de tous les objets qui s'y trouvent.
  <span class="productname">PostgreSQL</span> permet à un schéma de contenir
  des objets qui n'appartiennent pas à son propriétaire.
  Cela n'est possible que si le propriétaire du schéma transmet le privilège
  <code class="literal">CREATE</code> sur son schéma ou si un superutilisateur choisir
  d'y créer des objets.
 </p><p>
  La clause <code class="literal">IF NOT EXISTS</code> est une extension
  <span class="productname">PostgreSQL</span>.
 </p></div>

## Voir aussi { id="id-1.9.3.80.10" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterschema.html" title="ALTER SCHEMA"><span class="refentrytitle">ALTER SCHEMA</span></a>, <a class="xref" href="sql-dropschema.html" title="DROP SCHEMA"><span class="refentrytitle">DROP SCHEMA</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createrule.html" title="CREATE RULE"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE RULE</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/sql-createschema.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createsequence.html" title="CREATE SEQUENCE">CREATE SEQUENCE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/sql-createschema.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_schema.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
