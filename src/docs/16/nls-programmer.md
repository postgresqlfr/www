<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>57.2. Pour le développeur</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="nls-translator.html" title="57.1. Pour le traducteur" /><link rel="next" href="plhandler.html" title="Chapitre 58. Écrire un gestionnaire de langage procédural" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="nls.html">Support natif des langues</a></span> » <span class="breadcrumb-node">Pour le développeur</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="nls-translator.html" title="57.1. Pour le traducteur">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="nls.html" title="Chapitre 57. Support natif des langues">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="plhandler.html" title="Chapitre 58. Écrire un gestionnaire de langage procédural">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">57.1. Pour le traducteur </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 58. Écrire un gestionnaire de langage procédural</td></tr></table></div><div class="sect1" id="NLS-PROGRAMMER"><div class="titlepage"><div><div><h2 class="title" style="clear: both">57.2. Pour le développeur <a href="#NLS-PROGRAMMER" class="id_link">#</a></h2></div></div></div><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="nls-programmer.html#NLS-MECHANICS">57.2.1. Mécaniques</a></span></dt><dt><span class="sect2"><a href="nls-programmer.html#NLS-GUIDELINES">57.2.2. Guide d'écriture des messages</a></span></dt></dl></div><div class="sect2" id="NLS-MECHANICS"><div class="titlepage"><div><div><h3 class="title">57.2.1. Mécaniques <a href="#NLS-MECHANICS" class="id_link">#</a></h3></div></div></div><p>
    Cette section explique comment implémenter le support natif d'une langue dans
    un programme ou dans une bibliothèque qui fait partie de la distribution
    <span class="productname">PostgreSQL</span>. Actuellement, cela s'applique uniquement aux
    programmes C.
   </p><div class="procedure" id="id-1.10.8.3.2.3"><p class="title"><strong>Ajouter le support NLS à un programme</strong></p><ol class="procedure" type="1"><li class="step"><p>
      Le code suivant est inséré dans la séquence initiale du programme :
      </p><pre class="programlisting">#ifdef ENABLE_NLS
#include &lt;locale.h&gt;
#endif

...

#ifdef ENABLE_NLS
setlocale(LC_ALL, "");
bindtextdomain("<em class="replaceable"><code>nomprog</code></em>", LOCALEDIR);
textdomain("<em class="replaceable"><code>nomprog</code></em>");
#endif
      </pre><p>
      (<em class="replaceable"><code>nomprog</code></em> peut être choisi tout à fait librement).
     </p></li><li class="step"><p>
      Partout où un message candidat à la traduction est trouvé,
      un appel à <code class="function">gettext()</code> doit être inséré.
      Par exemple :
      </p><pre class="programlisting">fprintf(stderr, "panic level %d\n", lvl);
      </pre><p>
      devra être changé avec :
      </p><pre class="programlisting">fprintf(stderr, gettext("panic level %d\n"), lvl);
      </pre><p>
      (<code class="symbol">gettext</code> est défini comme une opération nulle si NLS
      n'est pas configuré).
     </p><p>
      Cela peut engendrer du fouillis. Un raccourci habituel consiste à
      utiliser :
      </p><pre class="programlisting">#define _(x) gettext(x)
      </pre><p>
      Une autre solution est envisageable si le programme effectue la plupart de ses
      communications via une fonction ou un nombre restreint de fonctions, telle
      <code class="function">ereport()</code> pour le moteur. Le fonctionnement interne de
      cette fonction peut alors être modifiée pour qu'elle appelle
      <code class="function">gettext</code> pour toutes les chaînes en entrée.
     </p></li><li class="step"><p>
      Un fichier <code class="filename">nls.mk</code> est ajouté dans le répertoire des
      sources du programme. Ce fichier sera lu comme un makefile. Les affectations
      des variables suivantes doivent être réalisées ici :

      </p><div class="variablelist"><dl class="variablelist"><dt><span class="term"><code class="varname">CATALOG_NAME</code></span></dt><dd><p>
          Le nom du programme tel que fourni lors de l'appel à
          <code class="function">textdomain()</code>.
         </p></dd><dt><span class="term"><code class="varname">GETTEXT_FILES</code></span></dt><dd><p>
          Liste des fichiers contenant les chaînes traduisibles, c'est-à-dire
          celles marquées avec <code class="function">gettext</code> ou avec une
          solution alternative. Il se peut que cette liste inclut pratiquement
          tous les fichiers sources du programme. Si cette liste est trop longue,
          le premier <span class="quote">« <span class="quote">fichier</span> »</span> peut être remplacé par un <code class="literal">+</code>
          et le deuxième mot représenter un fichier contenant un nom de fichier par
          ligne.
         </p></dd><dt><span class="term"><code class="varname">GETTEXT_TRIGGERS</code></span></dt><dd><p>
          Les outils qui engendrent des catalogues de messages pour les
          traducteurs ont besoin de connaître les appels de
          fonction contenant des chaînes à traduire. Par défaut, seuls les appels
          à <code class="function">gettext()</code> sont reconnus. Si <code class="function">_</code>
          ou d'autres identifiants sont utilisés, il est nécessaire de les lister ici.
          Si la chaîne traduisible n'est pas le premier argument,
          l'élément a besoin d'être de la forme <code class="literal">func:2</code> (pour
          le second argument).
          Si vous avez une fonction qui supporte les messages au format pluriel,
          l'élément ressemblera à <code class="literal">func:1,2</code>
          (identifiant les arguments singulier et pluriel du message).
         </p></dd></dl></div><p>
     </p></li><li class="step"><p>
      Ajouter un fichier <code class="filename">po/LINGUAS</code>, qui contiendra la liste
      des traductions fournies  --  initialement vide.
     </p></li></ol></div><p>
    Le système de construction s'occupera automatiquement de construire et
    installer les catalogues de messages.
   </p></div><div class="sect2" id="NLS-GUIDELINES"><div class="titlepage"><div><div><h3 class="title">57.2.2. Guide d'écriture des messages <a href="#NLS-GUIDELINES" class="id_link">#</a></h3></div></div></div><p>
    Voici quelques lignes de conduite pour l'écriture de messages facilement
    traduisibles.

    </p><div class="itemizedlist"><ul class="itemizedlist" style="list-style-type: disc; "><li class="listitem"><p>
       Ne pas construire de phrases à l'exécution, telles que :
       </p><pre class="programlisting">printf("Files were %s.\n", flag ? "copied" : "removed");
       </pre><p>
       L'ordre des mots d'une phrase peut être différent dans d'autres langues.
       De plus, même si <code class="function">gettext()</code> est correctement appelé sur chaque fragment,
       il pourrait être difficile de traduire séparément les fragments. Il est
       préférable de dupliquer un peu de code de façon à ce que chaque message à
       traduire forme un tout cohérent. Seuls les nombres, noms de fichiers et
       autres variables d'exécution devraient être insérés au moment de
       l'exécution dans le texte d'un message.
      </p></li><li class="listitem"><p>
       Pour des raisons similaires, ceci ne fonctionnera pas :
       </p><pre class="programlisting">printf("copied %d file%s", n, n!=1 ? "s" : "");
       </pre><p>
       parce que cette forme présume de la façon dont la forme plurielle est obtenue.
       L'idée de résoudre ce cas de la façon suivante :
       </p><pre class="programlisting">if (n==1)
    printf("copied 1 file");
else
    printf("copied %d files", n):
       </pre><p>
       sera source de déception. Certaines langues ont plus de deux formes avec
       des règles particulières. Il est souvent préférable de concevoir le
       message de façon à éviter le problème, par exemple ainsi :
       </p><pre class="programlisting">printf("number of copied files: %d", n);
       </pre><p>
      </p><p>
       Si vous voulez vraiment construire un message correctement pluralisé,
       il existe un support pour cela, mais il est un peu étrange. Quand vous
       générez un message d'erreur primaire ou détaillé dans
       <code class="function">ereport()</code>, vous pouvez écrire quelque-chose comme
       ceci :
       </p><pre class="programlisting">
errmsg_plural("copied %d file",
              "copied %d files",
              n,
              n)
       </pre><p>
       Le premier argument est la chaîne dans le format approprié pour la forme
       au singulier en anglais, le second est le format de chaîne approprié pour
       la forme plurielle en anglais, et le troisième est la valeur entière
       déterminant la forme à utiliser. Des arguments additionnels sont formatés
       suivant la chaîne de formatage comme d'habitude. (Habituellement, la
       valeur de contrôle de la pluralisation sera aussi une des valeurs à
       formater, donc elle sera écrite deux fois.) En anglais, cela n'importe
       que si <em class="replaceable"><code>n</code></em> est égale à 1 ou est différent de 1,
       mais dans d'autres langues, il pourrait y avoir plusieurs formes de
       pluriel. Le traducteur voit les deux formes anglaises comme un groupe
       et a l'opportunité de fournir des chaînes de substitution supplémentaires,
       la bonne étant sélectionnée suivant la valeur à l'exécution de
       <em class="replaceable"><code>n</code></em>.
      </p><p>
       Si vous avez besoin de pluraliser un message qui ne va pas directement à
       <code class="function">errmsg</code> ou <code class="function">errdetail</code>, vous devez
       utiliser la fonction sous-jacente <code class="function">ngettext</code>. Voir la
       documentation gettext.
      </p></li><li class="listitem"><p>
       Lorsque quelque chose doit être communiqué au traducteur, telle que la façon
       dont un message doit être aligné avec quelque autre sortie, on pourra faire
       précéder l'occurrence de la chaîne d'un commentaire commençant par
       <code class="literal">translator</code>, par exemple :
       </p><pre class="programlisting">/* translator: This message is not what it seems to be. */
       </pre><p>
       Ces commentaires sont copiés dans les catalogues de messages de façon à
       ce que les traducteurs les voient.
      </p></li></ul></div><p>
   </p></div></div></div></body></html>