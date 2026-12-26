<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>CREATE COLLATION</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="sql-createcast.html" title="CREATE CAST" /><link rel="next" href="sql-createconversion.html" title="CREATE CONVERSION" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="reference.html">Référence</a></span> » <span class="breadcrumb-link"><a href="sql-commands.html">Commandes SQL</a></span> » <span class="breadcrumb-node">CREATE COLLATION</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="sql-createcast.html" title="CREATE CAST">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="sql-commands.html" title="Commandes SQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="sql-createconversion.html" title="CREATE CONVERSION">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">CREATE CAST </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> CREATE CONVERSION</td></tr></table></div><div class="refentry" id="SQL-CREATECOLLATION"><div class="titlepage"></div><a id="id-1.9.3.59.1" class="indexterm"></a><div class="refnamediv"><h2><span class="refentrytitle">CREATE COLLATION</span></h2><p>CREATE COLLATION — définit une nouvelle collation</p></div><div class="refsynopsisdiv"><h2>Synopsis</h2><pre class="synopsis">
CREATE COLLATION [ IF NOT EXISTS ] <em class="replaceable"><code>nom</code></em> (
    [ LOCALE = <em class="replaceable"><code>locale</code></em>, ]
    [ LC_COLLATE = <em class="replaceable"><code>lc_collate</code></em>, ]
    [ LC_CTYPE = <em class="replaceable"><code>lc_ctype</code></em>, ]
    [ PROVIDER = <em class="replaceable"><code>provider</code></em>, ]
    [ DETERMINISTIC = <em class="replaceable"><code>boolean</code></em>, ]
    [ RULES = <em class="replaceable"><code>rules</code></em>, ]
    [ VERSION = <em class="replaceable"><code>version</code></em> ]
)
CREATE COLLATION [ IF NOT EXISTS ] <em class="replaceable"><code>nom</code></em> FROM <em class="replaceable"><code>collation_existante</code></em>
  </pre></div><div class="refsect1" id="SQL-CREATECOLLATION-DESCRIPTION"><h2>Description</h2><p>
   <code class="command">CREATE COLLATION</code> définit une nouvelle collation utilisant
   la configuration de locale du système d'exploitation spécifiée
   ou par copie d'une collation existante.
  </p><p>
   Pour pouvoir créer une collation, vous devez posséder
   le privilège <code class="literal">CREATE</code> sur le schéma de destination.
  </p></div><div class="refsect1" id="id-1.9.3.59.6"><h2>Paramètres</h2><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="literal">IF NOT EXISTS</code></span></dt><dd><p>
      Ne renvoie pas d'erreur si une collation du même nom existe déjà.  Une
      note est affichée dans ce cas.  Veuillez noter qu'il n'y a aucune
      garantie que la collation existante ait quelque rapport que ce soit avec
      la collation qui aurait été créée.
     </p></dd><dt><span class="term"><em class="replaceable"><code>nom</code></em></span></dt><dd><p>
      Le nom de la collation. Le nom de la collation peut être
      qualifié par le schéma. Si ce n'est pas le cas, la collation est définie
      dans le schéma courant. Le nom de la collation doit être unique au sein
      de ce schéma. (Le catalogue système peut contenir des collations de même nom
      pour d'autres encodages, mais ces dernières sont ignorées si l'encodage
      de la base de données ne correspond pas).
     </p></dd><dt><span class="term"><em class="replaceable"><code>locale</code></em></span></dt><dd><p>
      Le nom de la locale pour cette collation. Voir <a class="xref" href="collation.html#COLLATION-MANAGING-CREATE-LIBC" title="24.2.2.3.1. Collations libc">Section 24.2.2.3.1</a> et <a class="xref" href="collation.html#COLLATION-MANAGING-CREATE-ICU" title="24.2.2.3.2. Collations ICU">Section 24.2.2.3.2</a> pour les détails.
     </p><p>
      Si <em class="replaceable"><code>provider</code></em> vaut <code class="literal">libc</code>, c'est
      un raccourci pour configurer <code class="symbol">LC_COLLATE</code> et
      <code class="symbol">LC_CTYPE</code> à la fois. Si vous indiquez
      <em class="replaceable"><code>locale</code></em>, vous ne pouvez pas indiquer l'un de ces
      deux paramètres.
     </p></dd><dt><span class="term"><em class="replaceable"><code>lc_collate</code></em></span></dt><dd><p>
      Si <em class="replaceable"><code>provider</code></em> vaut <code class="literal">libc</code>,
      utilise la locale du systèm d'exploitation pour la catégorie
      de locale <code class="symbol">LC_COLLATE</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>lc_ctype</code></em></span></dt><dd><p>
      Si <em class="replaceable"><code>provider</code></em> vaut <code class="literal">libc</code>,
      utilise la locale du systèm d'exploitation pour la catégorie
      de locale <code class="symbol">LC_CTYPE</code>.
     </p></dd><dt><span class="term"><em class="replaceable"><code>provider</code></em></span></dt><dd><p>
      Spécifie le fournisseur à utiliser pour les services de locale associés
      à cette collation.  Les valeurs possibles sont :
      <code class="literal">icu</code><a id="id-1.9.3.59.6.2.6.2.1.2" class="indexterm"></a>
      (si le serveur a été compilé avec le support d'ICU) ou <code class="literal">libc</code>.
      <code class="literal">libc</code> est la valeur par défaut. Voir <a class="xref" href="locale.html#LOCALE-PROVIDERS" title="24.1.4. Fournisseurs de locale">Section 24.1.4</a> pour les détails.
     </p></dd><dt><span class="term"><code class="literal">DETERMINISTIC</code></span></dt><dd><p>
      Indique si la collation doit utiliser des comparaisons déterministes.
      La valeur par défaut est vraie. Une comparaison déterministe considère
      que les chaînes de caractères qui ne sont pas équivalentes à l'octet
      près ne sont pas égales, même si la comparaison logique a pour
      résultat qu'elles sont égales. PostgreSQL départage les égalités
      en utilisant une comparaison à l'octet.
      Une comparaison non déterministe peut faire que la collation est,
      par exemple, insensible à la casse ou aux accents. Pour cela, vous
      devez choisir une option <code class="literal">LOCALE</code> appropriée
      <span class="emphasis"><em>et</em></span> indiquer ici que la collation est non déterministe.
     </p><p>
      Les collations non déterministes sont supportées uniquement par
      le fournisseur ICU.
     </p></dd><dt><span class="term"><em class="replaceable"><code>rules</code></em></span></dt><dd><p>
       Indique des règles de collation supplémentaires pour personnaliser le
       comportement de la collation. Ceci est uniquement accepté par ICU. Voir
       <a class="xref" href="collation.html#ICU-TAILORING-RULES" title="24.2.3.4. Règles d'adaptation ICU">Section 24.2.3.4</a> pour les détails.
      </p></dd><dt><span class="term"><em class="replaceable"><code>version</code></em></span></dt><dd><p>
      Spécifie le texte de la version à stocker avec la collation.
      Normalement, ce paramètre devrait être omis, ce qui fera que la version
      sera calculée en fonction de la version courante de la collation telle
      que fournie par le système d'exploitation.  Cette option est prévue pour
      être utilisée par <code class="command">pg_upgrade</code> pour copier la version
      depuis une installation existante.
     </p><p>
      Voir aussi <a class="xref" href="sql-altercollation.html" title="ALTER COLLATION"><span class="refentrytitle">ALTER COLLATION</span></a> pour savoir comment
      gérer les incompatibilités de version de collations.
     </p></dd><dt><span class="term"><em class="replaceable"><code>collation_existante</code></em></span></dt><dd><p>
      Le nom d'une collation existante à copier. La nouvelle collation
      aura les mêmes propriétés que celle copiée, mais ce sera un objet
      indépendant.
     </p></dd></dl></div></div><div class="refsect1" id="SQL-CREATECOLLATION-NOTES"><h2>Notes</h2><p>
   <code class="command">CREATE COLLATION</code> acquiert un verrou <code class="literal">SHARE ROW
    EXCLUSIVE</code>, qui est exclusif avec lui-même, sur le catalogue
   système <code class="structname">pg_collation</code>, de sorte qu'une seule
   commande <code class="command">CREATE COLLATION</code> peut s'exécuter à la fois.
  </p><p>
   Utilisez <code class="command">DROP COLLATION</code> pour supprimer une collation
   définie par l'utilisateur.
  </p><p>
   Voir <a class="xref" href="collation.html#COLLATION-CREATE" title="24.2.2.3. Créer de nouveaux objets de collation">Section 24.2.2.3</a> pour plus d'informations sur la
   création de collations.
  </p><p>
   Lors de l'utilisation du fournisseur de collation <code class="literal">libc</code>,
   la locale doit être applicable à l'encodage actuel de la base de données.
   Voir <a class="xref" href="sql-createdatabase.html" title="CREATE DATABASE"><span class="refentrytitle">CREATE DATABASE</span></a> pour les règles précises.
  </p></div><div class="refsect1" id="SQL-CREATECOLLATION-EXAMPLES"><h2>Exemples</h2><p>
   Créer une collation à partir de la locale système
   <code class="literal">fr_FR.utf8</code>
   (en supposant que l'encodage de la base courante est <code class="literal">UTF8</code>):
   </p><pre class="programlisting">
CREATE COLLATION french (locale = 'fr_FR.utf8');
   </pre><p>
  </p><p>
   Pour créer une collation en utilisant le fournisseur ICU utilisant l'ordre
   de tri du carnet de téléphone allemand :
   </p><pre class="programlisting">
CREATE COLLATION german_phonebook (provider = icu, locale = 'de-u-co-phonebk');
   </pre><p>
  </p><p>
   Pour créer une collation en utilisant le fournisseur ICU, basé sur la locale
   ICU racine avec des règles personnalisées :
</p><pre class="programlisting">
CREATE COLLATION custom (provider = icu, locale = 'und', rules = '&amp;V &lt;&lt; w &lt;&lt;&lt; W');
</pre><p>
   Voir <a class="xref" href="collation.html#ICU-TAILORING-RULES" title="24.2.3.4. Règles d'adaptation ICU">Section 24.2.3.4</a> pour plus de détails et d'exemples
   sur la syntaxe des règles.
  </p><p>
   Créer une collation à partir d'une collation existante :
   </p><pre class="programlisting">
CREATE COLLATION german FROM "de_DE";
   </pre><p>
   Ceci peut être pratique pour pouvoir utiliser dans des applications des noms de collation
   indépendants du système d'exploitation.
  </p></div><div class="refsect1" id="SQL-CREATECOLLATION-COMPAT"><h2>Compatibilité</h2><p>
   Dans le standard SQL se trouve un ordre <code class="command">CREATE COLLATION</code>, mais
   il est limité à la copie d'une collation existante. La syntaxe de création d'une
   nouvelle collation est une extension
   <span class="productname">PostgreSQL</span>.
  </p></div><div class="refsect1" id="SQL-CREATECOLLATION-SEEALSO"><h2>Voir également</h2><span class="simplelist"><a class="xref" href="sql-altercollation.html" title="ALTER COLLATION"><span class="refentrytitle">ALTER COLLATION</span></a>, <a class="xref" href="sql-dropcollation.html" title="DROP COLLATION"><span class="refentrytitle">DROP COLLATION</span></a></span></div></div></div></body></html>