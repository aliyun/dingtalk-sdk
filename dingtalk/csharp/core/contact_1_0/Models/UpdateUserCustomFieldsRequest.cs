// This file is auto-generated, don't edit it. Thanks.

using System;
using System.Collections.Generic;
using System.IO;

using Tea;

namespace AlibabaCloud.SDK.Dingtalkcontact_1_0.Models
{
    public class UpdateUserCustomFieldsRequest : TeaModel {
        /// <summary>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("extAttrs")]
        [Validation(Required=false)]
        public List<UpdateUserCustomFieldsRequestExtAttrs> ExtAttrs { get; set; }
        public class UpdateUserCustomFieldsRequestExtAttrs : TeaModel {
            /// <summary>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("code")]
            [Validation(Required=false)]
            public string Code { get; set; }

            /// <summary>
            /// <para>This parameter is required.</para>
            /// </summary>
            [NameInMap("value")]
            [Validation(Required=false)]
            public UpdateUserCustomFieldsRequestExtAttrsValue Value { get; set; }
            public class UpdateUserCustomFieldsRequestExtAttrsValue : TeaModel {
                [NameInMap("images")]
                [Validation(Required=false)]
                public List<string> Images { get; set; }

                [NameInMap("text")]
                [Validation(Required=false)]
                public string Text { get; set; }

                [NameInMap("url")]
                [Validation(Required=false)]
                public string Url { get; set; }

            }

        }

        [NameInMap("extAttrsUpdateMode")]
        [Validation(Required=false)]
        public int? ExtAttrsUpdateMode { get; set; }

        /// <summary>
        /// <para>This parameter is required.</para>
        /// </summary>
        [NameInMap("userId")]
        [Validation(Required=false)]
        public string UserId { get; set; }

    }

}
