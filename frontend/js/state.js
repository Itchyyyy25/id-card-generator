const appState = {

    tenant: {
        id: "eqisi",
        display_name: "Excel Quality Integrated Solutions Inc.",        // full company name
        assets: {
            header_logo_url: "assets/images/header_logo.png", // local path for now
            logo_url: "assets/images/logo.png"         // local path for now
        },
        signatory: {
            name: "RODULFO M. MALACA",            // Rodulfo's full name
            title: "Authorized Signatory",           // his title
            signature_url: "assets/images/signature.png"    // local path for now
        }
    },

    employee: {
        id_number: "11916816",
        first_name: "ISIDRO",
        last_name: "UDANI",
        middle_initial: "A",
        suffix: "JR.",
        position: "JANITOR",
        photo_url: "assets/images/placeholder.png",
        address_line1: "BLOCK 3 LOT 9",
        address_line2: "PINAGSAMA PHASE 2 VILLAGE",
        address_line3: "TAGUIG CITY",
        emergency_contact: {
            name: "JAYSON AUSTRIA",
            number: "09123456789"
        }
    },

    ui: {
        active_side: "front",
        is_loading: false,
        pdf_generating: false
    },
    control_number: "000000000000"

}