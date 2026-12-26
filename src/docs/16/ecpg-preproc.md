<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>36.9. Directives de Préprocesseur</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="ecpg-errors.html" title="36.8. Gestion des Erreurs" /><link rel="next" href="ecpg-process.html" title="36.10. Traiter des Programmes en SQL Embarqué" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Directives de Préprocesseur</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="ecpg-errors.html" title="36.8. Gestion des Erreurs">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="ecpg-process.html" title="36.10. Traiter des Programmes en SQL Embarqué">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">36.8. Gestion des Erreurs </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> 36.10. Traiter des Programmes en SQL Embarqué</td></tr></table></div><div class="sect1" id="ECPG-PREPROC"><div class="titlepage"><div><div><h2 class="title" style="clear: both">36.9. Directives de Préprocesseur <a href="#ECPG-PREPROC" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ecpg-preproc.html#ECPG-INCLUDE">36.9.1. Inclure des Fichiers</a></span></dt><dt><span class="sect2"><a href="ecpg-preproc.html#ECPG-DEFINE">36.9.2. Les Directives define et undef</a></span></dt><dt><span class="sect2"><a href="ecpg-preproc.html#ECPG-IFDEF">36.9.3. Directives ifdef, ifndef, elif, else, et endif</a></span></dt></dl></div><p>
   Plusieurs directives de préprocesseur sont disponibles, qui modifient
   comment le préprocesseur <code class="command">ecpg</code> analyse et traite
   un fichier.
  </p><div class="sect2" id="ECPG-INCLUDE"><div class="titlepage"><div><div><h3 class="title">36.9.1. Inclure des Fichiers <a href="#ECPG-INCLUDE" class="id_link">#</a></h3></div></div></div><p>
    Pour inclure un fichier externe dans votre fichier SQL embarqué, utilisez :
    </p><pre class="programlisting">
EXEC SQL INCLUDE <em class="replaceable"><code>filename</code></em>;
EXEC SQL INCLUDE &lt;<em class="replaceable"><code>filename</code></em>&gt;;
EXEC SQL INCLUDE "<em class="replaceable"><code>filename</code></em>";
    </pre><p>
    Le préprocesseur de SQL embarqué recherchera un fichier appelé
    <code class="literal"><em class="replaceable"><code>filename</code></em>.h</code>,
    le préprocessera, et l'incluera dans la sortie C résultante. En
    conséquence de quoi, les ordres SQL embarqués dans le fichier inclus
    seront traités correctement.
   </p><p>
    Le préprocesseurs <code class="command">ecpg</code> cherchera un fichier dans
    plusieurs répertoires dans l'ordre suivant :

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem">répertoire courant</li><li class="listitem"><code class="filename">/usr/local/include</code></li><li class="listitem">Le répertoire d'inclusion de PostgreSQL, défini à la compilation (par exemple, <code class="filename">/usr/local/pgsql/include</code>)</li><li class="listitem"><code class="filename">/usr/include</code></li></ul></div><p>

    Mais quand <code class="literal">EXEC SQL INCLUDE
     "<em class="replaceable"><code>filename</code></em>"</code> est utilisé, seul
    le répertoire courant est parcouru.
   </p><p>
    Dans chaque répertoire, le préprocesseur recherchera d'abord le nom
    de fichier tel que spécifié, et si non trouvé, rajoutera <code class="literal">.h</code>
    au nom de fichier et essaiera à nouveau (sauf si le nom de fichier spécifié
    a déjà ce suffixe).
   </p><p>
    Notez que <code class="command">EXEC SQL INCLUDE</code> est <span class="emphasis"><em>différent</em></span> de:
    </p><pre class="programlisting">
#include &lt;<em class="replaceable"><code>filename</code></em>.h&gt;
    </pre><p>
    parce que ce fichier ne serait pas soumis au préprocessing des commandes SQL.
    Naturellement, vous pouvez continuer d'utiliser la directive C
    <code class="literal">#include</code> pour inclure d'autres fichiers d'entête.
    files.
   </p><div class="note"><h3 class="title">Note</h3><p>
     Le nom du fichier à inclure est sensible à la casse, même si le
     reste de la commande <code class="literal">EXEC SQL INCLUDE</code> suit les
     règles normales de sensibilité à la casse de SQL.
    </p></div></div><div class="sect2" id="ECPG-DEFINE"><div class="titlepage"><div><div><h3 class="title">36.9.2. Les Directives define et undef <a href="#ECPG-DEFINE" class="id_link">#</a></h3></div></div></div><p>
    Similaires aux directives <code class="literal">#define</code> qui sont connues en C,
    le SQL embarqué a un concept similaire :
    </p><pre class="programlisting">
EXEC SQL DEFINE <em class="replaceable"><code>name</code></em>;
EXEC SQL DEFINE <em class="replaceable"><code>name</code></em> <em class="replaceable"><code>value</code></em>;
    </pre><p>
    Vous pouvez donc définir un nom:
    </p><pre class="programlisting">
EXEC SQL DEFINE HAVE_FEATURE;
    </pre><p>
    Et vous pouvez aussi définir des constantes:
    </p><pre class="programlisting">
EXEC SQL DEFINE MYNUMBER 12;
EXEC SQL DEFINE MYSTRING 'abc';
    </pre><p>
    Utilisez <code class="literal">undef</code> pour supprimer une définition précédente :
    </p><pre class="programlisting">
EXEC SQL UNDEF MYNUMBER;
    </pre><p>
   </p><p>
    Bien sûr, vous pouvez continuer d'utiliser les versions C de <code class="literal">#define</code>
    et <code class="literal">#undef</code> dans votre programme SQL embarqué. La différence
    est le moment où vos valeurs définies sont évalues. Si vous utilisez
    <code class="literal">EXEC SQL DEFINE</code> alors la préprocesseur <code class="command">ecpg</code>
    évalue les définition et substitiue les valeurs. Par exemple si vous écrivez :
    </p><pre class="programlisting">
EXEC SQL DEFINE MYNUMBER 12;
...
EXEC SQL UPDATE Tbl SET col = MYNUMBER;
    </pre><p>
    alors <code class="command">ecpg</code> fera d'emblée la substitution et votre compilateur C ne
    verra jamais aucun nom ou identifiant <code class="literal">MYNUMBER</code>. Notez que vous ne
    pouvez pas utiliser <code class="literal">#define</code> pour une constante que vous allez utiliser
    dans une requête SQL embarquée parce que dans ce cas le précomipilateur SQL embarqué
    n'est pas capable de voir cette déclaration.
   </p><p>
    Si plusieurs fichiers en entrée sont nommés sur la ligne de commande du
    pré-processeur <code class="command">ecpg</code>, les effets de
    <code class="literal">EXEC SQL DEFINE</code> et <code class="literal">EXEC SQL UNDEF</code> 
    ne se transmettent pas entre fichiers : chaque fichier commence
    uniquement avec les symboles définis par les options
    <code class="option">-D</code> sur la ligne de commande.
   </p></div><div class="sect2" id="ECPG-IFDEF"><div class="titlepage"><div><div><h3 class="title">36.9.3. Directives ifdef, ifndef, elif, else, et endif <a href="#ECPG-IFDEF" class="id_link">#</a></h3></div></div></div><p>
    Vous pouvez utiliser les directives suivantes pour compiler des sections de code
    sous condition :

    </p><div class="variablelist"><dl class="variablelist"><dt id="ECPG-IFDEF-IFDEF"><span class="term"><code class="literal">EXEC SQL ifdef <em class="replaceable"><code>nom</code></em>;</code></span> <a href="#ECPG-IFDEF-IFDEF" class="id_link">#</a></dt><dd><p>
        Vérifie un <em class="replaceable"><code>nom</code></em> et traite les lignes suivante si
        <em class="replaceable"><code>nom</code></em> a été créé avec <code class="literal">EXEC SQL define
         <em class="replaceable"><code>nom</code></em></code>.
       </p></dd><dt id="ECPG-IFDEF-IFNDEF"><span class="term"><code class="literal">EXEC SQL ifndef <em class="replaceable"><code>nom</code></em>;</code></span> <a href="#ECPG-IFDEF-IFNDEF" class="id_link">#</a></dt><dd><p>
        Vérifie un <em class="replaceable"><code>nom</code></em> et traite les lignes suivantes si
        <em class="replaceable"><code>nom</code></em> <span class="emphasis"><em>n'a pas</em></span> été défini avec
        <code class="literal">EXEC SQL define <em class="replaceable"><code>nom</code></em></code>.
       </p></dd><dt id="ECPG-IFDEF-ELIF"><span class="term"><code class="literal">EXEC SQL elif <em class="replaceable"><code>name</code></em>;</code></span> <a href="#ECPG-IFDEF-ELIF" class="id_link">#</a></dt><dd><p>
        Commence une section alternative optionnelle après une directive
        <code class="literal">EXEC SQL ifdef <em class="replaceable"><code>name</code></em></code> ou
        <code class="literal">EXEC SQL ifndef <em class="replaceable"><code>name</code></em></code>. Il
        peut y avoir autant de sections <code class="literal">elif</code> que nécessaire.
        Les lignes suivant un <code class="literal">elif</code> seront traitées si
        <em class="replaceable"><code>name</code></em> a été défini <span class="emphasis"><em>et</em></span>
        qu'aucune section précédente pour la même construction
        <code class="literal">ifdef</code>/<code class="literal">ifndef</code>...<code class="literal">endif</code>
        n'a été traitée.
       </p></dd><dt id="ECPG-IFDEF-ELSE"><span class="term"><code class="literal">EXEC SQL else;</code></span> <a href="#ECPG-IFDEF-ELSE" class="id_link">#</a></dt><dd><p>
        Commence une section finale, optionnelle, après une directive
        <code class="literal">EXEC SQL ifdef <em class="replaceable"><code>name</code></em></code> ou
        <code class="literal">EXEC SQL ifndef <em class="replaceable"><code>name</code></em></code>. Les
        lignes suivantes seront traitées si aucune section précédente de la même
        construction
        <code class="literal">ifdef</code>/<code class="literal">ifndef</code>...<code class="literal">endif</code>
        n'a été traitée.
       </p></dd><dt id="ECPG-IFDEF-ENDIF"><span class="term"><code class="literal">EXEC SQL endif;</code></span> <a href="#ECPG-IFDEF-ENDIF" class="id_link">#</a></dt><dd><p>
        Termine une construction
        <code class="literal">ifdef</code>/<code class="literal">ifndef</code>...<code class="literal">endif</code>.
        Les lignes suivantes sont traitées normalement.
       </p></dd></dl></div><p>
   </p><p>
    Les constructions
    <code class="literal">ifdef</code>/<code class="literal">ifndef</code>...<code class="literal">endif</code>
    peuvent être imbriquées, jusqu'à 127 niveaux.
   </p><p>
    Cet exemple compilera exactement une des trois commandes <code class="literal">SET
     TIMEZONE</code> :
    </p><pre class="programlisting">
EXEC SQL ifdef TZVAR;
EXEC SQL SET TIMEZONE TO TZVAR;
EXEC SQL elif TZNAME;
EXEC SQL SET TIMEZONE TO TZNAME;
EXEC SQL else;
EXEC SQL SET TIMEZONE TO 'GMT';
EXEC SQL endif;
    </pre><p>
   </p></div></div></div></body></html>