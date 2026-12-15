// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkminutes_1_0.models;

import com.aliyun.tea.*;

public class UpdateNextDeviceRecordTaskAttributesResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public UpdateNextDeviceRecordTaskAttributesResponseBody body;

    public static UpdateNextDeviceRecordTaskAttributesResponse build(java.util.Map<String, ?> map) throws Exception {
        UpdateNextDeviceRecordTaskAttributesResponse self = new UpdateNextDeviceRecordTaskAttributesResponse();
        return TeaModel.build(map, self);
    }

    public UpdateNextDeviceRecordTaskAttributesResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public UpdateNextDeviceRecordTaskAttributesResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public UpdateNextDeviceRecordTaskAttributesResponse setBody(UpdateNextDeviceRecordTaskAttributesResponseBody body) {
        this.body = body;
        return this;
    }
    public UpdateNextDeviceRecordTaskAttributesResponseBody getBody() {
        return this.body;
    }

}
