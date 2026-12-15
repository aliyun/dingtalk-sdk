<?php

// This file is auto-generated, don't edit it. Thanks.

namespace AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result;

use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data\contractNameRule;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data\files;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data\fillers;
use AlibabaCloud\SDK\Dingtalk\Vcontract_1_0\Models\QueryTemplateDetailResponseBody\result\data\signers;
use AlibabaCloud\Tea\Model;

class data extends Model
{
    /**
     * @description 模板所属主体 ID。
     *
     * @var string
     */
    public $companyId;

    /**
     * @description 模板所属主体名称。
     *
     * @var string
     */
    public $companyName;

    /**
     * @description 合同名称规则。
     *
     * @var contractNameRule
     */
    public $contractNameRule;

    /**
     * @description 专属外部数据源类型，无时为空。
     *
     * @var string
     */
    public $externalDataSourceType;

    /**
     * @description 实际文件来源类型。
     *
     * @var string
     */
    public $fileSourceType;

    /**
     * @description 文件和普通控件。
     *
     * @var files[]
     */
    public $files;

    /**
     * @description 填写方定义。
     *
     * @var fillers[]
     */
    public $fillers;

    /**
     * @description 当前发布版本发布时间，毫秒。
     *
     * @var int
     */
    public $publishedTime;

    /**
     * @description 签署方定义。
     *
     * @var signers[]
     */
    public $signers;

    /**
     * @description 模板 ID。
     *
     * @var string
     */
    public $templateId;

    /**
     * @description 模板名称。
     *
     * @var string
     */
    public $templateName;

    /**
     * @description 模板实际状态。
     *
     * @var string
     */
    public $templateStatus;

    /**
     * @description 当前发布版本 ID，无发布版本时为空。
     *
     * @var string
     */
    public $versionId;
    protected $_name = [
        'companyId' => 'companyId',
        'companyName' => 'companyName',
        'contractNameRule' => 'contractNameRule',
        'externalDataSourceType' => 'externalDataSourceType',
        'fileSourceType' => 'fileSourceType',
        'files' => 'files',
        'fillers' => 'fillers',
        'publishedTime' => 'publishedTime',
        'signers' => 'signers',
        'templateId' => 'templateId',
        'templateName' => 'templateName',
        'templateStatus' => 'templateStatus',
        'versionId' => 'versionId',
    ];

    public function validate() {}

    public function toMap()
    {
        $res = [];
        if (null !== $this->companyId) {
            $res['companyId'] = $this->companyId;
        }
        if (null !== $this->companyName) {
            $res['companyName'] = $this->companyName;
        }
        if (null !== $this->contractNameRule) {
            $res['contractNameRule'] = null !== $this->contractNameRule ? $this->contractNameRule->toMap() : null;
        }
        if (null !== $this->externalDataSourceType) {
            $res['externalDataSourceType'] = $this->externalDataSourceType;
        }
        if (null !== $this->fileSourceType) {
            $res['fileSourceType'] = $this->fileSourceType;
        }
        if (null !== $this->files) {
            $res['files'] = [];
            if (null !== $this->files && \is_array($this->files)) {
                $n = 0;
                foreach ($this->files as $item) {
                    $res['files'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->fillers) {
            $res['fillers'] = [];
            if (null !== $this->fillers && \is_array($this->fillers)) {
                $n = 0;
                foreach ($this->fillers as $item) {
                    $res['fillers'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->publishedTime) {
            $res['publishedTime'] = $this->publishedTime;
        }
        if (null !== $this->signers) {
            $res['signers'] = [];
            if (null !== $this->signers && \is_array($this->signers)) {
                $n = 0;
                foreach ($this->signers as $item) {
                    $res['signers'][$n++] = null !== $item ? $item->toMap() : $item;
                }
            }
        }
        if (null !== $this->templateId) {
            $res['templateId'] = $this->templateId;
        }
        if (null !== $this->templateName) {
            $res['templateName'] = $this->templateName;
        }
        if (null !== $this->templateStatus) {
            $res['templateStatus'] = $this->templateStatus;
        }
        if (null !== $this->versionId) {
            $res['versionId'] = $this->versionId;
        }

        return $res;
    }

    /**
     * @param array $map
     *
     * @return data
     */
    public static function fromMap($map = [])
    {
        $model = new self();
        if (isset($map['companyId'])) {
            $model->companyId = $map['companyId'];
        }
        if (isset($map['companyName'])) {
            $model->companyName = $map['companyName'];
        }
        if (isset($map['contractNameRule'])) {
            $model->contractNameRule = contractNameRule::fromMap($map['contractNameRule']);
        }
        if (isset($map['externalDataSourceType'])) {
            $model->externalDataSourceType = $map['externalDataSourceType'];
        }
        if (isset($map['fileSourceType'])) {
            $model->fileSourceType = $map['fileSourceType'];
        }
        if (isset($map['files'])) {
            if (!empty($map['files'])) {
                $model->files = [];
                $n = 0;
                foreach ($map['files'] as $item) {
                    $model->files[$n++] = null !== $item ? files::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['fillers'])) {
            if (!empty($map['fillers'])) {
                $model->fillers = [];
                $n = 0;
                foreach ($map['fillers'] as $item) {
                    $model->fillers[$n++] = null !== $item ? fillers::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['publishedTime'])) {
            $model->publishedTime = $map['publishedTime'];
        }
        if (isset($map['signers'])) {
            if (!empty($map['signers'])) {
                $model->signers = [];
                $n = 0;
                foreach ($map['signers'] as $item) {
                    $model->signers[$n++] = null !== $item ? signers::fromMap($item) : $item;
                }
            }
        }
        if (isset($map['templateId'])) {
            $model->templateId = $map['templateId'];
        }
        if (isset($map['templateName'])) {
            $model->templateName = $map['templateName'];
        }
        if (isset($map['templateStatus'])) {
            $model->templateStatus = $map['templateStatus'];
        }
        if (isset($map['versionId'])) {
            $model->versionId = $map['versionId'];
        }

        return $model;
    }
}
