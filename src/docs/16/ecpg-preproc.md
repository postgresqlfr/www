---
title: "36.9. Directives de Préprocesseur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="client-interfaces.html">Interfaces client</a></span> » <span class="breadcrumb-link"><a href="ecpg.html"><span class="application">ECPG</span>  --  <acronym class="acronym">SQL</acronym> embarqué en C</a></span> » <span class="breadcrumb-node">Directives de Préprocesseur</span><div class="supported-versions">Supported Versions: <a href="../18/ecpg-preproc.html">18</a> / <a href="../17/ecpg-preproc.html">17</a> / <strong>16</strong> / <a href="../15/ecpg-preproc.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="ecpg-errors.html" title="36.8. Gestion des Erreurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.8. Gestion des Erreurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/ecpg-preproc.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ecpg-process.html" title="36.10. Traiter des Programmes en SQL Embarqué">36.10. Traiter des Programmes en SQL Embarqué <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 36\.9\. Directives de Préprocesseur { id="ECPG-PREPROC" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="ecpg-preproc.html#ECPG-INCLUDE">36.9.1. Inclure des Fichiers</a></span></dt><dt><span class="sect2"><a href="ecpg-preproc.html#ECPG-DEFINE">36.9.2. Les Directives define et undef</a></span></dt><dt><span class="sect2"><a href="ecpg-preproc.html#ECPG-IFDEF">36.9.3. Directives ifdef, ifndef, elif, else, et endif</a></span></dt></dl></div><p>
   Plusieurs directives de préprocesseur sont disponibles, qui modifient
   comment le préprocesseur <code class="command">ecpg</code> analyse et traite
   un fichier.
  </p></div>

### 36\.9\.1\. Inclure des Fichiers { id="ECPG-INCLUDE" }

<div class="pgContent"><p>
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
    </p></div></div>

### 36\.9\.2\. Les Directives define et undef { id="ECPG-DEFINE" }

<div class="pgContent"><p>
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
   </p></div>

### 36\.9\.3\. Directives ifdef, ifndef, elif, else, et endif { id="ECPG-IFDEF" }

<div class="pgContent"><p>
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
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="ecpg-errors.html" title="36.8. Gestion des Erreurs"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 36.8. Gestion des Erreurs</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="ecpg.html" title="Chapitre 36. ECPG  --  SQL embarqué en C"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/ecpg-preproc.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="ecpg-process.html" title="36.10. Traiter des Programmes en SQL Embarqué">36.10. Traiter des Programmes en SQL Embarqué <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/ecpg-preproc.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/ecpg.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
