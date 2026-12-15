// This file is auto-generated, don't edit it. Thanks.
package com.aliyun.dingtalkdvi_1_0.models;

import com.aliyun.tea.*;

public class GetKanjianDeviceResponse extends TeaModel {
    @NameInMap("headers")
    public java.util.Map<String, String> headers;

    @NameInMap("statusCode")
    public Integer statusCode;

    @NameInMap("body")
    public GetKanjianDeviceResponseBody body;

    public static GetKanjianDeviceResponse build(java.util.Map<String, ?> map) throws Exception {
        GetKanjianDeviceResponse self = new GetKanjianDeviceResponse();
        return TeaModel.build(map, self);
    }

    public GetKanjianDeviceResponse setHeaders(java.util.Map<String, String> headers) {
        this.headers = headers;
        return this;
    }
    public java.util.Map<String, String> getHeaders() {
        return this.headers;
    }

    public GetKanjianDeviceResponse setStatusCode(Integer statusCode) {
        this.statusCode = statusCode;
        return this;
    }
    public Integer getStatusCode() {
        return this.statusCode;
    }

    public GetKanjianDeviceResponse setBody(GetKanjianDeviceResponseBody body) {
        this.body = body;
        return this;
    }
    public GetKanjianDeviceResponseBody getBody() {
        return this.body;
    }

}
