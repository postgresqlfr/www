<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>8.18. Types domaine</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="rangetypes.html" title="8.17. Types intervalle de valeurs" /><link rel="next" href="datatype-oid.html" title="8.19. Types identifiant d'objet" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="sql.html">Langage SQL</a></span> » <span class="breadcrumb-link"><a href="datatype.html">Types de données</a></span> » <span class="breadcrumb-node">Types domaine</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="rangetypes.html" title="8.17. Types intervalle de valeurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="datatype.html" title="Chapitre 8. Types de données">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="datatype-oid.html" title="8.19. Types identifiant d'objet">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">8.17. Types intervalle de valeurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 8.19. Types identifiant d'objet</td></tr></table></div><div class="sect1" id="DOMAINS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">8.18. Types domaine <a href="#DOMAINS" class="id_link">#</a></h2></div></div></div><a id="id-1.5.7.26.2" class="indexterm"></a><a id="id-1.5.7.26.3" class="indexterm"></a><p>
      Un <em class="firstterm">domaine</em> est un type de données défini par
      l'utilisateur. Il est basé sur un autre <em class="firstterm">type
       sous-jacent</em>. En option, il peut avoir des contraintes qui
      restreignent les valeurs valides à un sous-ensemble de ce que permettrait
      le type sous-jacent. Pour le reste, il se comporte comme le type
      sous-jacent  --  par exemple, tout opérateur ou fonction qui peut être
      appliqué au type sous-jacent fonctionne avec le domaine. Le type
      sous-jacent peut être tout type, interne ou défini par l'utilisateur, type
      enum, type tableau, type composé, type intervalle ou autre domaine.
     </p><p>
      Par exemple, nous pouvons créer un domaine sur des entiers qui n'accepte
      que des valeurs positives :
      </p><pre class="programlisting">
CREATE DOMAIN posint AS integer CHECK (VALUE &gt; 0);
CREATE TABLE mytable (id posint);
INSERT INTO mytable VALUES(1);   -- works
INSERT INTO mytable VALUES(-1);  -- fails
      </pre><p>
     </p><p>
      Quand un opérateur ou une fonction du type sous-jacent est appliqué à la
      valeur d'un domaine, le domaine est automatiquement converti vers le type
      sous-jacent. Donc, par exemple, le résultat de <code class="literal">mytable.id -
       1</code> est considéré être de type <code class="type">integer</code>, et non pas
      <code class="type">posint</code>. Nous pouvons écrire <code class="literal">(mytable.id -
       1)::posint</code> pour convertir le résultat avec le type
      <code class="type">posint</code>, causant une nouvelle vérification des contraintes du
      domaine. Dans ce cas, cela résultera en une erreur si l'expression a été
      appliquée à une valeur de 1 pour <code class="structfield">id</code>. Affecter
      une valeur du type sous-jacent à un champ ou variable du type domaine est
      autorisé sans forcer une conversion explicite, mais les contraintes du
      domaine seront vérifiées.
     </p><p>
      Pour plus d'informations, voir <a class="xref" href="sql-createdomain.html" title="CREATE DOMAIN"><span class="refentrytitle">CREATE DOMAIN</span></a>.
     </p></div></div></body></html>