<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Transitional//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-transitional.dtd"><html xmlns="http://www.w3.org/1999/xhtml"><head><meta http-equiv="Content-Type" content="text/html; charset=UTF-8" /><title>56.4. Conventions diverses de codage</title><link rel="stylesheet" type="text/css" href="stylesheet.css" /><link rev="made" href="pgsql-docs@lists.postgresql.org" /><meta name="generator" content="DocBook XSL Stylesheets Vsnapshot" /><link rel="prev" href="error-style-guide.html" title="56.3. Guide de style des messages d'erreur" /><link rel="next" href="nls.html" title="Chapitre 57. Support natif des langues" /></head><body id="docContent" class="container-fluid col-10"><div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="source.html">Conventions de codage pour PostgreSQL</a></span> » <span class="breadcrumb-node">Conventions diverses de codage</span><div class="navfooter"><hr /><table width="100%" summary="Navigation footer"><tr><td width="40%" align="left"><a accesskey="p" href="error-style-guide.html" title="56.3. Guide de style des messages d'erreur">Précédent</a> </td><td width="20%" align="center"><a accesskey="u" href="source.html" title="Chapitre 56. Conventions de codage pour PostgreSQL">Niveau supérieur</a></td><td width="40%" align="right"> <a accesskey="n" href="nls.html" title="Chapitre 57. Support natif des langues">Suivant</a></td></tr><tr><td width="40%" align="left" valign="top">56.3. Guide de style des messages d'erreur </td><td width="20%" align="center"><a accesskey="h" href="index.html" title="Documentation PostgreSQL 16.15">Sommaire</a></td><td width="40%" align="right" valign="top"> Chapitre 57. Support natif des langues</td></tr></table></div><div class="sect1" id="SOURCE-CONVENTIONS"><div class="titlepage"><div><div><h2 class="title" style="clear: both">56.4. Conventions diverses de codage <a href="#SOURCE-CONVENTIONS" class="id_link">#</a></h2></div></div></div><div class="simplesect" id="SOURCE-CONVENTIONS-C-STANDARD"><div class="titlepage"><div><div><h3 class="title">Standard C <a href="#SOURCE-CONVENTIONS-C-STANDARD" class="id_link">#</a></h3></div></div></div><p>
     Le code dans <span class="productname">PostgreSQL</span> devrait seulement se
     baser sur les fonctionnalités disponibles dans le standard C99. Ceci
     signifie qu'un compilateur se conformant au standard C99 doit être
     capable de compiler PostgreSQL, à l'exception possible de quelques
     parties dépendantes de la plateforme.
    </p><p>
     Certaines fonctionnalités incluses dans le standard C99 ne sont
     actuellement pas autorisées dans le code principal de
     <span class="productname">PostgreSQL</span>. Ceci inclut actuellement les
     tableaux de longueur variable, les déclarations mêlées dans le code, les
     commentaires <code class="literal">//</code>, les noms de caractères universels.
     Les raisons incluent entre autre la portabilité et les pratiques
     historiques.
    </p><p>
     Les fonctionnalités des révisions ultérieures du standard C ou du
     compilateur peuvent être utilisées si un contournement est fourni.
    </p><p>
     Par exemple <code class="literal">_Static_assert()</code> et
     <code class="literal">__builtin_constant_p</code> sont actuellement utilisés, même
     s'ils font partie, respectivement, d'une révision plus récente du
     standard C et d'une extension <span class="productname">GCC</span>. S'ils ne
     sont pas disponibles, nous retournons respectivement vers l'utilisation
     d'un remplacement C99 compatible réalisant les mêmes vérifications, mais
     émet des messages plutôt incompréhensibles et nous n'utilisons pas
     <code class="literal">__builtin_constant_p</code>.
    </p></div><div class="simplesect" id="SOURCE-CONVENTIONS-MACROS-INLINE"><div class="titlepage"><div><div><h3 class="title">Macros du style fonctions et fonctions inline <a href="#SOURCE-CONVENTIONS-MACROS-INLINE" class="id_link">#</a></h3></div></div></div><p>
     Les macros avec arguments et les fonctions <code class="literal">static inline</code>
     peuvent être utilisés. Ces dernières sont préférables s'il y a un risque
     de multiples évaluations si elles sont écrites en tant que macro, comme le
     cas avec 
</p><pre class="programlisting">
#define Max(x, y)       ((x) &gt; (y) ? (x) : (y))
   </pre><p>
   ou quand la macro deviendrait très longue. Dans d'autres cas, il est
   possible d'utiliser des macros ou au moins plus facilement. Par
   exemple parce que des expressions de types divers ont besoin d'être passées
   à la macro.
  </p><p>
   Quand la définition d'une fonction inline référence des symboles
   (autrement dit des variables, des fonctions) uniquement disponibles dans le
   moteur, la fonction pourrait ne pas être visible lorsqu'elle est incluse
   dans le code frontend.
   </p><pre class="programlisting">
#ifndef FRONTEND
static inline MemoryContext
MemoryContextSwitchTo(MemoryContext context)
{
    MemoryContext old = CurrentMemoryContext;

    CurrentMemoryContext = context;
    return old;
}
#endif   /* FRONTEND */
   </pre><p>
   Dans cet exemple, <code class="literal">CurrentMemoryContext</code>, qui est
   seulement disponible dans le moteur, est référencé et la fonction
   est donc cachée avec un <code class="literal">#ifndef FRONTEND</code>. Cette règle
   existe parce que certains compilateurs émettent des références aux symboles
   contenus dans les fonctions inline même si la fonction n'est pas utilisée.
  </p></div><div class="simplesect" id="SOURCE-CONVENTIONS-SIGNAL-HANDLERS"><div class="titlepage"><div><div><h3 class="title">Écrire des gestionnaires de signaux <a href="#SOURCE-CONVENTIONS-SIGNAL-HANDLERS" class="id_link">#</a></h3></div></div></div><p>
   Pour pouvoir être exécuté à l'intérieur d'un gestionnaire de signal, le
   code doit être écrit avec beaucoup d'attention. Le problème fondamental
   est qu'une gestion de signal peut interrompre le code à tout moment, sauf
   s'il est bloqué. Si le code à l'intérieur d'un gestionnaire de signal
   utilise le même état que le code en dehors, un grand chaos peut survenir.
   Comme exemple, pensez à ce qui arriverait si un gestionnaire de signal
   essaie d'obtenir un verrou qui est déjà détenu par le code interrompu.
  </p><p>
   En dehors d'arrangements spéciaux, le code dans les gestionnaires de
   signaux doit seulement appeler des fonctions saines de signal
   asynchrone (d'après la définition de POSIX) et accèder à des variables
   de type <code class="literal">volatile sig_atomic_t</code>. Quelques fonctions
   dans <code class="command">postgres</code> sont aussi déclarées comme saines pour
   les signaux, notamment <code class="literal">SetLatch()</code>.
  </p><p>
   Dans la plupart des cas, les gestionnaires de signaux ne devraient rien
   faire de plus que de noter qu'un signal est arrivé, et réveiller du code
   à l'extérieur du gestionnaire en utilisant un
   <span class="foreignphrase"><em class="foreignphrase">latch</em></span>. Voici un exemple d'un tel
   gestionnaire :
   </p><pre class="programlisting">
static void
handle_sighup(SIGNAL_ARGS)
{
    int         save_errno = errno;

    got_SIGHUP = true;
    SetLatch(MyLatch);

    errno = save_errno;
}
   </pre><p>
   <code class="literal">errno</code> est sauvegardé puis restauré parce que
   <code class="function">SetLatch()</code> pourrait le modifier. Si cela n'était pas
   fait, le code interrompi qui était en train d'inspecter
   <code class="varname">errno</code> pourrait voir la mauvaise valeur.
  </p></div><div class="simplesect" id="SOURCE-CONVENTIONS-FUNCTION-POINTERS"><div class="titlepage"><div><div><h3 class="title">Appeler des pointeurs de fonction <a href="#SOURCE-CONVENTIONS-FUNCTION-POINTERS" class="id_link">#</a></h3></div></div></div><p>
   Pour plus de clarté, il est préféré de déréférencer explicitement un
   pointeur de fonction lors de l'appel de cette fonction si le pointeur est
   une simple variable, par exemple :
   </p><pre class="programlisting">
(*emit_log_hook) (edata);
   </pre><p>
   (même si <code class="literal">emit_log_hook(edata)</code> fonctionnerait aussi).
   Quand le pointeur de fonction fait partie d'une structure, la ponctuation
   supplémentaire peut et devrait habituellement être omise. Par
   exemple :
   </p><pre class="programlisting">
paramInfo-&gt;paramFetch(paramInfo, paramId);
   </pre><p>
  </p></div></div></div></body></html>