// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class UpdateUserCustomFieldsRequest extends TeaModel {
    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("extAttrs")
    public java.util.List<UpdateUserCustomFieldsRequestExtAttrs> extAttrs;

    @NameInMap("extAttrsUpdateMode")
    public Integer extAttrsUpdateMode;

    /**
     * <p>This parameter is required.</p>
     */
    @NameInMap("userId")
    public String userId;

    public static UpdateUserCustomFieldsRequest build(java.util.Map<String, ?> map) throws Exception {
        UpdateUserCustomFieldsRequest self = new UpdateUserCustomFieldsRequest();
        return TeaModel.build(map, self);
    }

    public UpdateUserCustomFieldsRequest setExtAttrs(java.util.List<UpdateUserCustomFieldsRequestExtAttrs> extAttrs) {
        this.extAttrs = extAttrs;
        return this;
    }
    public java.util.List<UpdateUserCustomFieldsRequestExtAttrs> getExtAttrs() {
        return this.extAttrs;
    }

    public UpdateUserCustomFieldsRequest setExtAttrsUpdateMode(Integer extAttrsUpdateMode) {
        this.extAttrsUpdateMode = extAttrsUpdateMode;
        return this;
    }
    public Integer getExtAttrsUpdateMode() {
        return this.extAttrsUpdateMode;
    }

    public UpdateUserCustomFieldsRequest setUserId(String userId) {
        this.userId = userId;
        return this;
    }
    public String getUserId() {
        return this.userId;
    }

    public static class UpdateUserCustomFieldsRequestExtAttrsValue extends TeaModel {
        @NameInMap("images")
        public java.util.List<String> images;

        @NameInMap("text")
        public String text;

        @NameInMap("url")
        public String url;

        public static UpdateUserCustomFieldsRequestExtAttrsValue build(java.util.Map<String, ?> map) throws Exception {
            UpdateUserCustomFieldsRequestExtAttrsValue self = new UpdateUserCustomFieldsRequestExtAttrsValue();
            return TeaModel.build(map, self);
        }

        public UpdateUserCustomFieldsRequestExtAttrsValue setImages(java.util.List<String> images) {
            this.images = images;
            return this;
        }
        public java.util.List<String> getImages() {
            return this.images;
        }

        public UpdateUserCustomFieldsRequestExtAttrsValue setText(String text) {
            this.text = text;
            return this;
        }
        public String getText() {
            return this.text;
        }

        public UpdateUserCustomFieldsRequestExtAttrsValue setUrl(String url) {
            this.url = url;
            return this;
        }
        public String getUrl() {
            return this.url;
        }

    }

    public static class UpdateUserCustomFieldsRequestExtAttrs extends TeaModel {
        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("code")
        public String code;

        /**
         * <p>This parameter is required.</p>
         */
        @NameInMap("value")
        public UpdateUserCustomFieldsRequestExtAttrsValue value;

        public static UpdateUserCustomFieldsRequestExtAttrs build(java.util.Map<String, ?> map) throws Exception {
            UpdateUserCustomFieldsRequestExtAttrs self = new UpdateUserCustomFieldsRequestExtAttrs();
            return TeaModel.build(map, self);
        }

        public UpdateUserCustomFieldsRequestExtAttrs setCode(String code) {
            this.code = code;
            return this;
        }
        public String getCode() {
            return this.code;
        }

        public UpdateUserCustomFieldsRequestExtAttrs setValue(UpdateUserCustomFieldsRequestExtAttrsValue value) {
            this.value = value;
            return this;
        }
        public UpdateUserCustomFieldsRequestExtAttrsValue getValue() {
            return this.value;
        }

    }

}
