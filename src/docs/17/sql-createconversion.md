---
title: "CREATE CONVERSION"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 17.11</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE CONVERSION</span><div class="supported-versions">Supported Versions: <a href="../18/sql-createconversion.html">18</a> / <strong>17</strong> / <a href="../16/sql-createconversion.html">16</a> / <a href="../15/sql-createconversion.html">15</a></div><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createcollation.html" title="CREATE COLLATION">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createdatabase.html" title="CREATE DATABASE">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE COLLATION </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 17.11">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE DATABASE</td></tr></table></div><a id="SQL-CREATECONVERSION"></a><div class="titlepage"></div><a id="id-1.9.3.60.1" class="indexterm"></a></div>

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
   </p><pre class="programlisting">CREATE CONVERSION maconv FOR 'UTF8' TO 'LATIN1' FROM mafonc;
   </pre><p>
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

<div class="pgContent"><span class="simplelist"><a class="xref" href="sql-alterconversion.html" title="ALTER CONVERSION"><span class="refentrytitle">ALTER CONVERSION</span></a>, <a class="xref" href="sql-createfunction.html" title="CREATE FUNCTION"><span class="refentrytitle">CREATE FUNCTION</span></a>, <a class="xref" href="sql-dropconversion.html" title="DROP CONVERSION"><span class="refentrytitle">DROP CONVERSION</span></a></span></div>
