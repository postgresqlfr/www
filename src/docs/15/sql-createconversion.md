---
title: "CREATE CONVERSION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 15.19</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE CONVERSION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createconversion.html">18</a> / <a href="../17/sql-createconversion.html">17</a> / <a href="../16/sql-createconversion.html">16</a> / <strong>15</strong></div><nav class="pg-nav"><a class="pg-nav-prev" href="sql-createcollation.html" title="CREATE COLLATION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE COLLATION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-createconversion.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createdatabase.html" title="CREATE DATABASE">CREATE DATABASE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><a id="SQL-CREATECONVERSION"></a><div class="titlepage"></div><a id="id-1.9.3.60.1" class="indexterm"></a></div>

## <span class="refentrytitle">CREATE CONVERSION</span>

<div class="pgContent"><p>CREATE CONVERSION — Définir une nouvelle conversion d'encodage</p></div>

## Synopsis

<div class="pgContent"><pre class="synopsis">CREATE [ DEFAULT ] CONVERSION <em class="replaceable"><code>nom</code></em>
    FOR <em class="replaceable"><code>codage_source</code></em> TO <em class="replaceable"><code>codage_dest</code></em> FROM <em class="replaceable"><code>nom_fonction</code></em>
  </pre></div>

## Description { id="SQL-CREATECONVERSION-DESCRIPTION" }

<div class="pgContent"><p>
   <code class="command">CREATE CONVERSION</code> définit une nouvelle conversion entre
   les encodages de caractères.
  </p><p>
   Les conversions marquées <code class="literal">DEFAULT</code> peuvent être utilisées
   pour automatiser une conversion d'encodage entre le client et le serveur.
   Pour cela, deux conversions, de l'encodage A vers l'encodage B
   <span class="emphasis"><em>et</em></span> de l'encodage B vers l'encodage A, doivent être
   définies.
  </p><p>
   Pour créer une conversion, il est nécessaire de posséder les droits
   <code class="literal">EXECUTE</code> sur la fonction et
   <code class="literal">CREATE</code> sur le schéma de destination.
  </p></div>

## Paramètres { id="id-1.9.3.60.6" }

<div class="pgContent"><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">DEFAULT</code></span></dt><dd><p>
      La clause <code class="literal">DEFAULT</code> indique une conversion par
      défaut entre l'encodage source et celui de destination. Il ne peut
      y avoir, dans un schéma, qu'une seule conversion par défaut pour un couple d'encodages.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la conversion. Il peut être qualifié du nom du schéma.
      Dans la cas contraire, la conversion est définie dans le schéma
      courant. Le nom de la conversion est obligatoirement unique dans un schéma.
     </p></dd><dt><span class="term"><em class="replaceable"><code>codage_source</code></em></span></dt><dd><p>
      Le nom de l'encodage source.
     </p></dd><dt><span class="term"><em class="replaceable"><code>codage_dest</code></em></span></dt><dd><p>
      Le nom de l'encodage destination.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom_fonction</code></em></span></dt><dd><p>
      La fonction utilisée pour réaliser la conversion. Son nom peut être
      qualifié du nom du schéma. Dans le cas contraire, la
      fonction est recherchée dans le chemin.
     </p><p>
      La fonction a la signature suivante :

      </p><pre class="programlisting">conv_proc(
    integer,  -- ID encodage source
    integer,  -- ID encodage destination
    cstring,  -- chaîne source (chaîne C terminée par un caractère nul)
    internal, -- destination (chaîne C terminée par un caractère nul)
    integer,  -- longueur de la chaîne source
    boolean   -- si true, ne renvoie pas une erreur si la conversion échoue
) RETURNS integer;
</pre><p>

       La valeur renvoyée est le nombre d'octets de la source qui ont été
       convertis avec succès. Si le dernier argument vaut false, la fonction
       doit renvoyer une erreur en cas d'entrée invalide, et la valeur de
       retour est toujours égale à la longueur de la chaîne source.
     </p></dd></dl></div></div>

## Notes { id="SQL-CREATECONVERSION-NOTES" }

<div class="pgContent"><p>
   Ni l'encodage source ni l'encodage destination ne peuvent être
   <code class="literal">SQL_ASCII</code>, car le comportement du serveur pour les cas
   impliquant l'encodage <code class="literal">SQL_ASCII</code> <span class="quote">« <span class="quote">encoding</span> »</span>
   est codé en dur.
  </p><p>
   <code class="command">DROP CONVERSION</code> est utilisé pour supprimer une conversion
   utilisateur.
  </p><p>
   Il se peut que les droits requis pour créer une conversion soient modifiées dans une version ultérieure.
  </p></div>

## Exemples { id="SQL-CREATECONVERSION-EXAMPLES" }

<div class="pgContent"><p>
   Création d'une conversion de l'encodage <code class="literal">UTF8</code> vers l'encodage
   <code class="literal">LATIN1</code> en utilisant <code class="function">mafonc</code> :
   </p></div>

```sql
CREATE CONVERSION maconv FOR 'UTF8' TO 'LATIN1' FROM mafonc;
   
```

<div class="pgContent"><p>
  </p></div>

## Compatibilité { id="SQL-CREATECONVERSION-COMPAT" }

<div class="pgContent"><p>
   <code class="command">CREATE CONVERSION</code> est une extension
   <span class="productname">PostgreSQL</span>. Il n'existe pas d'instruction
   <code class="command">CREATE CONVERSION</code> dans le standard SQL. Par contre, il
   existe une instruction <code class="command">CREATE TRANSLATION</code> qui est très
   similaire dans son but et sa syntaxe.
  </p></div>

## Voir aussi { id="SQL-CREATECONVERSION-SEEALSO" }

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterconversion.html" title="ALTER CONVERSION"><span class="refentrytitle">ALTER CONVERSION</span></a>, <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>, <a class="xref" href="sql-dropconversion.html" title="DROP CONVERSION"><span class="refentrytitle">DROP CONVERSION</span></a></span><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="sql-createcollation.html" title="CREATE COLLATION"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> CREATE COLLATION</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 15.19"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="sql-commands.html" title="Commandes SQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/15/sql-createconversion.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="sql-createdatabase.html" title="CREATE DATABASE">CREATE DATABASE <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/15/sql-createconversion.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ref/create_conversion.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
