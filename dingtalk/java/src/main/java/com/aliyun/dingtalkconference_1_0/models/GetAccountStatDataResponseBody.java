// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkconference_1_0.models;

import com.aliyun.tea.*;

public class GetAccountStatDataResponseBody extends TeaModel {
    @NameInMap("result")
    public java.util.List<GetAccountStatDataResponseBodyResult> result;

    public static GetAccountStatDataResponseBody build(java.util.Map<String, ?> map) throws Exception {
        GetAccountStatDataResponseBody self = new GetAccountStatDataResponseBody();
        return TeaModel.build(map, self);
    }

    public GetAccountStatDataResponseBody setResult(java.util.List<GetAccountStatDataResponseBodyResult> result) {
        this.result = result;
        return this;
    }
    public java.util.List<GetAccountStatDataResponseBodyResult> getResult() {
        return this.result;
    }

    public static class GetAccountStatDataResponseBodyResult extends TeaModel {
        @NameInMap("content")
        public String content;

        @NameInMap("desc")
        public String desc;

        @NameInMap("hoverText")
        public String hoverText;

        @NameInMap("itemType")
        public String itemType;

        @NameInMap("title")
        public String title;

        public static GetAccountStatDataResponseBodyResult build(java.util.Map<String, ?> map) throws Exception {
            GetAccountStatDataResponseBodyResult self = new GetAccountStatDataResponseBodyResult();
            return TeaModel.build(map, self);
        }

        public GetAccountStatDataResponseBodyResult setContent(String content) {
            this.content = content;
            return this;
        }
        public String getContent() {
            return this.content;
        }

        public GetAccountStatDataResponseBodyResult setDesc(String desc) {
            this.desc = desc;
            return this;
        }
        public String getDesc() {
            return this.desc;
        }

        public GetAccountStatDataResponseBodyResult setHoverText(String hoverText) {
            this.hoverText = hoverText;
            return this;
        }
        public String getHoverText() {
            return this.hoverText;
        }

        public GetAccountStatDataResponseBodyResult setItemType(String itemType) {
            this.itemType = itemType;
            return this;
        }
        public String getItemType() {
            return this.itemType;
        }

        public GetAccountStatDataResponseBodyResult setTitle(String title) {
            this.title = title;
            return this;
        }
        public String getTitle() {
            return this.title;
        }

    }

}
