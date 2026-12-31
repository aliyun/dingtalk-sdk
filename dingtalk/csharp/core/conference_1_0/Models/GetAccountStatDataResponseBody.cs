// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkconference_1_0.Models
{
    public class GetAccountStatDataResponseBody : TeaModel {
        [NameInMap("result")]
        [Validation(Required=false)]
        public List<GetAccountStatDataResponseBodyResult> Result { get; set; }
        public class GetAccountStatDataResponseBodyResult : TeaModel {
            [NameInMap("content")]
            [Validation(Required=false)]
            public string Content { get; set; }

            [NameInMap("desc")]
            [Validation(Required=false)]
            public string Desc { get; set; }

            [NameInMap("hoverText")]
            [Validation(Required=false)]
            public string HoverText { get; set; }

            [NameInMap("itemType")]
            [Validation(Required=false)]
            public string ItemType { get; set; }

            [NameInMap("title")]
            [Validation(Required=false)]
            public string Title { get; set; }

        }

    }

}
