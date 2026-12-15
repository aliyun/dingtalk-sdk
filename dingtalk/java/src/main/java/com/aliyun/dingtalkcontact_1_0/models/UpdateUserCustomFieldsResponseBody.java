// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkcontact_1_0.models;

import com.aliyun.tea.*;

public class UpdateUserCustomFieldsResponseBody extends TeaModel {
    @NameInMap("result")
    public Boolean result;

    public static UpdateUserCustomFieldsResponseBody build(java.util.Map<String, ?> map) throws Exception {
        UpdateUserCustomFieldsResponseBody self = new UpdateUserCustomFieldsResponseBody();
        return TeaModel.build(map, self);
    }

    public UpdateUserCustomFieldsResponseBody setResult(Boolean result) {
        this.result = result;
        return this;
    }
    public Boolean getResult() {
        return this.result;
    }

}
