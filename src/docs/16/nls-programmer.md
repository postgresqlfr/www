---
title: "57.2. Pour le développeur"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="nls.html">Support natif des langues</a></span> » <span class="breadcrumb-node">Pour le développeur</span><div class="supported-versions">Supported Versions: <a href="../18/nls-programmer.html">18</a> / <a href="../17/nls-programmer.html">17</a> / <strong>16</strong> / <a href="../15/nls-programmer.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="nls-translator.html" title="57.1. Pour le traducteur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 57.1. Pour le traducteur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="nls.html" title="Chapitre 57. Support natif des langues"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/nls-programmer.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plhandler.html" title="Chapitre 58. Écrire un gestionnaire de langage procédural">Chapitre 58. Écrire un gestionnaire de langage procédural <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 57\.2\. Pour le développeur { id="NLS-PROGRAMMER" }

<div class="pgContent"><div class="toc"><dl class="toc"><dt><span class="sect2"><a href="nls-programmer.html#NLS-MECHANICS">57.2.1. Mécaniques</a></span></dt><dt><span class="sect2"><a href="nls-programmer.html#NLS-GUIDELINES">57.2.2. Guide d'écriture des messages</a></span></dt></dl></div></div>

### 57\.2\.1\. Mécaniques { id="NLS-MECHANICS" }

<div class="pgContent"><p>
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
   </p></div>

### 57\.2\.2\. Guide d'écriture des messages { id="NLS-GUIDELINES" }

<div class="pgContent"><p>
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
   </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="nls-translator.html" title="57.1. Pour le traducteur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 57.1. Pour le traducteur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="nls.html" title="Chapitre 57. Support natif des langues"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/nls-programmer.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="plhandler.html" title="Chapitre 58. Écrire un gestionnaire de langage procédural">Chapitre 58. Écrire un gestionnaire de langage procédural <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/nls-programmer.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/nls.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
