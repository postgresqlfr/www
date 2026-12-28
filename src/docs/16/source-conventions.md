---
title: "56.4. Conventions diverses de codage"
---

<div class="pgContent"><span class="breadcrumb-link"><a href="index.html">Documentation PostgreSQL 16.15</a></span> » <span class="breadcrumb-link"><a href="internals.html">Internes</a></span> » <span class="breadcrumb-link"><a href="source.html">Conventions de codage pour PostgreSQL</a></span> » <span class="breadcrumb-node">Conventions diverses de codage</span><div class="supported-versions">Supported Versions: <a href="../18/source-conventions.html">18</a> / <a href="../17/source-conventions.html">17</a> / <strong>16</strong> / <a href="../15/source-conventions.html">15</a></div><nav class="pg-nav"><a class="pg-nav-prev" href="error-style-guide.html" title="56.3. Guide de style des messages d&#x27;erreur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 56.3. Guide de style des messages d&#x27;erreur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="source.html" title="Chapitre 56. Conventions de codage pour PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/source-conventions.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="nls.html" title="Chapitre 57. Support natif des langues">Chapitre 57. Support natif des langues <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav></div>

## 56\.4\. Conventions diverses de codage { id="SOURCE-CONVENTIONS" }

### Standard C { id="SOURCE-CONVENTIONS-C-STANDARD" }

<div class="pgContent"><p>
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
    </p></div>

### Macros du style fonctions et fonctions inline { id="SOURCE-CONVENTIONS-MACROS-INLINE" }

<div class="pgContent"><p>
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
  </p></div>

### Écrire des gestionnaires de signaux { id="SOURCE-CONVENTIONS-SIGNAL-HANDLERS" }

<div class="pgContent"><p>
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
  </p></div>

### Appeler des pointeurs de fonction { id="SOURCE-CONVENTIONS-FUNCTION-POINTERS" }

<div class="pgContent"><p>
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
  </p><nav class="pg-nav pg-nav-bottom"><a class="pg-nav-prev" href="error-style-guide.html" title="56.3. Guide de style des messages d&#x27;erreur"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M9.4 233.4c-12.5 12.5-12.5 32.8 0 45.3l192 192c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3L77.3 256 246.6 86.6c12.5-12.5 12.5-32.8 0-45.3s-32.8-12.5-45.3 0l-192 192z"/></svg></span> 56.3. Guide de style des messages d&#x27;erreur</a><span class="pg-nav-middle"><a class="pg-nav-home" href="index.html" title="Documentation PostgreSQL 16.15"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M277.8 8.6c-12.3-11.4-31.3-11.4-43.5 0l-224 208c-9.6 9-12.8 22.9-8 35.1S18.8 272 32 272h16v176c0 35.3 28.7 64 64 64h288c35.3 0 64-28.7 64-64V272h16c13.2 0 25-8.1 29.8-20.3s1.6-26.2-8-35.1zM240 320h32c26.5 0 48 21.5 48 48v96H192v-96c0-26.5 21.5-48 48-48"/></svg></span> Sommaire</a><a class="pg-nav-up" href="source.html" title="Chapitre 56. Conventions de codage pour PostgreSQL"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 384 512"><path fill="currentColor" d="M214.6 9.4c-12.5-12.5-32.8-12.5-45.3 0l-160 160c-12.5 12.5-12.5 32.8 0 45.3s32.8 12.5 45.3 0L160 109.3V480c0 17.7 14.3 32 32 32s32-14.3 32-32V109.3l105.4 105.4c12.5 12.5 32.8 12.5 45.3 0s12.5-32.8 0-45.3l-160-160z"/></svg></span> Niveau supérieur</a><a class="pg-nav-extra" href="https://www.postgresql.org/docs/16/source-conventions.html"><span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><path fill="currentColor" d="M351.9 280H161c2.9 64.5 17.2 123.9 37.5 167.4 11.4 24.5 23.7 41.8 35.1 52.4 11.2 10.5 18.9 12.2 22.9 12.2s11.7-1.7 22.9-12.2c11.4-10.6 23.7-28 35.1-52.4 20.3-43.5 34.6-102.9 37.5-167.4zm-191-48h190.9c-2.8-64.5-17.1-123.9-37.4-167.4-11.4-24.4-23.7-41.8-35.1-52.4C268.1 1.7 260.4 0 256.4 0s-11.7 1.7-22.9 12.2c-11.4 10.6-23.7 28-35.1 52.4-20.3 43.5-34.6 102.9-37.5 167.4m-48 0c3.5-85.6 25.6-165.1 57.9-217.3C78.7 47.3 10.9 131.2 1.5 232zM1.5 280c9.4 100.8 77.2 184.7 169.3 217.3-32.3-52.2-54.4-131.7-57.9-217.3zm398.4 0c-3.5 85.6-25.6 165.1-57.9 217.3 92.1-32.7 159.9-116.5 169.3-217.3zm111.4-48C501.9 131.2 434.1 47.3 342 14.7c32.3 52.2 54.4 131.7 57.9 217.3z"/></svg></span> Version originale</a></span><a class="pg-nav-next" href="nls.html" title="Chapitre 57. Support natif des langues">Chapitre 57. Support natif des langues <span class="twemoji"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 512"><path fill="currentColor" d="M311.1 233.4c12.5 12.5 12.5 32.8 0 45.3l-192 192c-12.5 12.5-32.8 12.5-45.3 0s-12.5-32.8 0-45.3L243.2 256 73.9 86.6c-12.5-12.5-12.5-32.8 0-45.3s32.8-12.5 45.3 0l192 192z"/></svg></span></a></nav><div class="pg-correction"><p class="pg-correction-title">Proposer une correction</p><ul><li><strong>Sur le fond</strong> : si vous voyez quelque chose dans la documentation qui n'est pas correct, qui ne correspond pas à votre expérience de la fonctionnalité concernée ou qui demande à être précisé, utilisez <a href="https://www.postgresql.org/account/comments/new/16/source-conventions.html">ce formulaire</a> pour signaler un problème de documentation au projet PostgreSQL (en anglais).</li><li><strong>Sur la traduction</strong> : si la traduction française est fausse, maladroite ou incomplète, <a href="https://github.com/postgresqlfr/www/edit/main/trad/sources.po">modifiez le fichier de traduction</a> sur GitHub.</li></ul></div></div>
