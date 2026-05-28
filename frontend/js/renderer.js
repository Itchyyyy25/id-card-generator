
function resolvePath(obj, path) {
    return path.split('.').reduce(function(current, key) {
        return current ? current[key] : null;
    }, obj);
}


// ─── MAIN RENDER FUNCTION ────────────────────────────────────
function renderCard() {

    // STEP 1: inject text fields
    const textFields = document.querySelectorAll('[data-field]');
    
    textFields.forEach(function(element) {
        const path = element.getAttribute('data-field');
        const value = resolvePath(appState, path);
        
        if (value !== null && value !== undefined) {
            element.textContent = value;

            // overflow protection — applies to long string fields
            const length = value.toString().length;
            if (length < 25) {
                element.classList.add('text-normal');
            } else if (length < 40) {
                element.classList.add('text-medium');
            } else {
                element.classList.add('text-small');
            }
        }
    });


    // STEP 2: inject image sources
    const imageFields = document.querySelectorAll('[data-src]');
    
    imageFields.forEach(function(element) {
        const path = element.getAttribute('data-src');
        const value = resolvePath(appState, path);
        
        if (value !== null && value !== undefined) {
            element.src = value;
        }
    });
}


// ─── RUN ON LOAD ─────────────────────────────────────────────
renderCard();